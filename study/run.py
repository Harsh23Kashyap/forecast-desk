"""Frozen retrospective shortlist evaluation; no forecasting models are run."""
import csv
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
def canon(s):return s.strip().lower().replace(' ','_').replace('-','_')
def finite(s):return bool(s.strip()) and math.isfinite(float(s))
def load():
    metrics=list(csv.DictReader((ROOT/'data/metrics_summary_wide_cleaned.csv').open()))
    records=list(csv.DictReader((ROOT/'data/merged_gift_results_cleaned.csv').open()))
    values={}
    for r in metrics:
        if finite(r['omega']):values.setdefault(canon(r['dataset_base']),[]).append(float(r['omega']))
    omega={k:sum(v)/len(v) for k,v in values.items()}
    tasks={}
    for r in records:
        task=r['dataset'];base=canon(task.split('/')[0])
        if base not in omega:continue
        assert r['model'] not in tasks.setdefault(task,{}),'Duplicate task/model'
        tasks[task][r['model']]=float(r['sMAPE[0.5]']) if finite(r['sMAPE[0.5]']) else math.nan
    allmodels=sorted({m for t in tasks.values() for m in t})
    models=[m for m in allmodels if all(m in t and math.isfinite(t[m]) and t[m]>=0 for t in tasks.values())]
    bases=sorted({canon(t.split('/')[0]) for t in tasks})
    assert len(bases)>=10 and len(models)>=10
    return omega,tasks,models,bases,sorted(set(allmodels)-set(models))

def main():
    omega,tasks,models,bases,excluded=load()
    taxonomy=json.loads((ROOT/'data/model_types.json').read_text())
    group={b:sorted(t for t in tasks if canon(t.split('/')[0])==b) for b in bases}
    rank={}
    for task,errors in tasks.items():
        sortederrors=sorted(errors[m] for m in models)
        rank[task]={m:Fraction(sortederrors.index(errors[m])+1+len(sortederrors)-sortederrors[::-1].index(errors[m]),2) for m in models}
    base_rank={b:{m:sum((rank[t][m] for t in group[b]),Fraction())/len(group[b]) for m in models} for b in bases}
    records=[]
    for base in bases:
        train=[b for b in bases if b!=base]
        near=sorted(train,key=lambda b:(abs(omega[b]-omega[base]),b))[:5]
        def ordering(bs):return sorted(models,key=lambda m:(sum((base_rank[b][m] for b in bs),Fraction())/len(bs),m))
        global_order=ordering(train)
        allowed={'zero-shot'} if omega[base]>.5 else {'statistical','deep-learning'} if omega[base]<.4 else set(taxonomy.values())
        family=[m for m in global_order if taxonomy.get(m) in allowed]
        family_order=family+[m for m in global_order if m not in family]
        orders={'global':global_order,'omega_nearest':ordering(near),'paper_family':family_order,'alphabetical':models}
        oracle={t:min(tasks[t][m] for m in models) for t in group[base]}
        for budget in [1,3,5,10]:
            for policy,order in orders.items():
                chosen=order[:budget]
                per_task=[{'task':t,'oracle':oracle[t],'retained':min(tasks[t][m] for m in chosen)} for t in group[base]]
                records.append({'base':base,'omega':omega[base],'budget':budget,'policy':policy,'selected':chosen,'neighbours':near if policy=='omega_nearest' else [],'family_fallback':max(0,budget-len(family)) if policy=='paper_family' else 0,'tasks':per_task,'excess':sum(t['retained']-t['oracle'] for t in per_task)/len(per_task)})
            seed_values=[]
            for seed in range(100):
                order=sorted(models,key=lambda m:hashlib.sha256(f'shortlist:{seed}:{m}'.encode()).hexdigest())[:budget]
                seed_values.append([min(tasks[t][m] for m in order) for t in group[base]])
            means=np.mean(seed_values,axis=0).tolist()
            per_task=[{'task':t,'oracle':oracle[t],'retained':v} for t,v in zip(group[base],means)]
            records.append({'base':base,'omega':omega[base],'budget':budget,'policy':'random_expected','selected':None,'neighbours':[],'family_fallback':0,'tasks':per_task,'seed_retained':seed_values,'excess':sum(t['retained']-t['oracle'] for t in per_task)/len(per_task)})
    summary={'base_count':len(bases),'task_count':len(tasks),'model_count':len(models),'excluded_models':excluded,'budgets':{}}
    for budget in [1,3,5,10]:
        stats={}
        for policy in ['global','omega_nearest','paper_family','alphabetical','random_expected']:
            rr=[r for r in records if r['budget']==budget and r['policy']==policy]
            stats[policy]={'macro_excess':sum(r['excess'] for r in rr)/len(rr),'task_mean_excess':sum(t['retained']-t['oracle'] for r in rr for t in r['tasks'])/sum(len(r['tasks']) for r in rr)}
        summary['budgets'][str(budget)]=stats
    indexed={(r['base'],r['budget'],r['policy']):r for r in records}
    differences=np.array([indexed[b,3,'omega_nearest']['excess']-indexed[b,3,'global']['excess'] for b in bases])
    rng=np.random.default_rng(20261213)
    boot=differences[rng.integers(0,len(bases),size=(10000,len(bases)))].mean(axis=1)
    summary['primary']={'comparison':'omega_nearest minus global; lower is better','budget':3,'macro_difference':float(differences.mean()),'paired_base_bootstrap_95':np.percentile(boot,[2.5,97.5]).tolist(),'wins':int(sum(differences < -1e-12)),'ties':int(sum(abs(differences)<=1e-12)),'losses':int(sum(differences>1e-12))}
    for name,data in [('records',records),('summary',summary)]: (ROOT/f'results/{name}.json').write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
    print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
