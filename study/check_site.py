from pathlib import Path
import hashlib,json,csv,math
root=Path(__file__).resolve().parents[1]
for f,h in json.loads((root/'EVIDENCE_SEAL.json').read_text()).items():assert hashlib.sha256((root/f).read_bytes()).hexdigest()==h,f
body=(root/'website/data.json').read_bytes();assert hashlib.sha256(body).hexdigest()==json.loads((root/'website/data-pin.json').read_text())['sha256']
d=json.loads(body);original=json.loads((root/'results/records.json').read_text());assert d['summary']==json.loads((root/'results/summary.json').read_text())
raw={(r['dataset'],r['model']):float(r['sMAPE[0.5]']) for r in csv.DictReader((root/'data/merged_gift_results_cleaned.csv').open())}
assert len(d['records'])==len(original)==540
n=0
for projected,source in zip(d['records'],original):
 for k,v in source.items():
  if k not in ['seed_retained','tasks']:assert projected[k]==v
 for a,b in zip(projected['tasks'],source['tasks']):
  for k,v in b.items():assert a[k]==v
  expected={m:raw[b['task'],m] for m in source['selected']} if source['selected'] else None
  assert a['selected_errors']==expected
  n+=len(expected or {})
assert (root/'website/UPSTREAM_LICENSE.txt').read_bytes()==(root/'licenses/UPSTREAM_LICENSE').read_bytes()
print('All540projected selections and',n,'model/task values match source;11scientific seals unchanged')
