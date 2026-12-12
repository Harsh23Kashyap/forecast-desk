"""Independent pairwise-rank and explicit subset verification from source CSVs."""
import csv
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def canonical(s):return s.strip().lower().replace(' ','_').replace('-','_')
def close(a,b):assert math.isclose(a,b,rel_tol=1e-11,abs_tol=1e-12),(a,b)
def main():
    metric_rows=list(csv.DictReader((ROOT/'data/metrics_summary_wide_cleaned.csv').open()))
    descriptor={}
    for r in metric_rows:
        if r['omega'].strip() and math.isfinite(float(r['omega'])):descriptor.setdefault(canonical(r['dataset_base']),[]).append(float(r['omega']))
    omega={b:math.fsum(v)/len(v) for b,v in descriptor.items()}
    rows=list(csv.DictReader((ROOT/'data/merged_gift_results_cleaned.csv').open()))
    table={};group={}
    for r in rows:
        task=r['dataset'];b=canonical(task.split('/')[0])
        if b not in omega:continue
        assert (task,r['model']) not in table
        table[task,r['model']]=float(r['sMAPE[0.5]'])
        group.setdefault(b,set()).add(task)
    tasks=sorted({t for t,m in table});allmodels=sorted({m for t,m in table})
    models=[m for m in allmodels if all((t,m) in table and math.isfinite(table[t,m]) and table[t,m]>=0 for t in tasks)]
    taxonomy=json.loads((ROOT/'data/model_types.json').read_text())
    ranks={}
    for b,tt in group.items():
        ranks[b]={}
        for m in models:
            task_ranks=[]
            for t in tt:
                lower=sum(table[t,n]<table[t,m] for n in models)
                equal=sum(table[t,n]==table[t,m] for n in models)
                task_ranks.append(Fraction(2*lower+equal+1,2))
            ranks[b][m]=sum(task_ranks,Fraction())/len(task_ranks)
    records=json.loads((ROOT/'results/records.json').read_text())
    assert len(records)==len(group)*4*5
    seen=set()
    for r in records:
        b,k,policy=r['base'],r['budget'],r['policy'];key=(b,k,policy);assert key not in seen;seen.add(key)
        train=set(group)-{b}
        nearest=sorted(train,key=lambda x:(abs(omega[x]-omega[b]),x))[:5]
        def order(bb):return sorted(models,key=lambda m:(sum((ranks[x][m] for x in bb),Fraction())/len(bb),m))
        global_rank=order(train)
        if policy=='omega_nearest':chosen=order(nearest)[:k];assert r['neighbours']==nearest
        elif policy=='global':chosen=global_rank[:k]
        elif policy=='alphabetical':chosen=models[:k]
        elif policy=='paper_family':
            types={'zero-shot'} if omega[b]>.5 else {'statistical','deep-learning'} if omega[b]<.4 else set(taxonomy.values())
            allowed=[m for m in global_rank if taxonomy[m] in types]
            chosen=(allowed+[m for m in global_rank if m not in allowed])[:k]
            assert r['family_fallback']==max(0,k-len(allowed))
        else:assert policy=='random_expected';chosen=None
        assert chosen==r['selected'];close(r['omega'],omega[b]);assert [v['task'] for v in r['tasks']]==sorted(group[b])
        for i,taskrow in enumerate(r['tasks']):
            t=taskrow['task'];close(taskrow['oracle'],min(table[t,m] for m in models))
            if chosen is not None:expected=min(table[t,m] for m in chosen)
            else:
                vv=[]
                for seed in range(100):
                    random_set=sorted(models,key=lambda m:hashlib.sha256(('shortlist:'+str(seed)+':'+m).encode()).hexdigest())[:k]
                    v=min(table[t,m] for m in random_set);close(v,r['seed_retained'][seed][i]);vv.append(v)
                expected=math.fsum(vv)/100
            close(taskrow['retained'],expected)
        close(r['excess'],math.fsum(v['retained']-v['oracle'] for v in r['tasks'])/len(r['tasks']))
    summary=json.loads((ROOT/'results/summary.json').read_text())
    assert summary['base_count']==len(group) and summary['model_count']==len(models) and summary['task_count']==len(tasks)
    for budget,stats in summary['budgets'].items():
        for policy,values in stats.items():
            rr=[r for r in records if r['budget']==int(budget) and r['policy']==policy]
            close(values['macro_excess'],math.fsum(r['excess'] for r in rr)/len(rr))
            close(values['task_mean_excess'],math.fsum(v['retained']-v['oracle'] for r in rr for v in r['tasks'])/sum(len(r['tasks']) for r in rr))
    indexed={(r['base'],r['policy']):r['excess'] for r in records if r['budget']==3}
    diffs=[indexed[b,'omega_nearest']-indexed[b,'global'] for b in sorted(group)]
    close(summary['primary']['macro_difference'],math.fsum(diffs)/len(diffs))
    for name,count in [('wins',sum(d<-1e-12 for d in diffs)),('ties',sum(abs(d)<=1e-12 for d in diffs)),('losses',sum(d>1e-12 for d in diffs))]:assert summary['primary'][name]==count
    print('Independent source joins, pairwise ranks, all policy subsets and retained errors verified:',len(records),'rows')
if __name__=='__main__':main()
