from pathlib import Path
import csv,json,hashlib
root=Path(__file__).resolve().parents[1]
records=json.loads((root/'results/records.json').read_text())
# Seed-level controls remain in raw research; the app uses their recorded expectations.
rows=[{k:v for k,v in r.items() if k!='seed_retained'} for r in records]
source=list(csv.DictReader((root/'data/merged_gift_results_cleaned.csv').open()))
raw={(r['dataset'],r['model']):float(r['sMAPE[0.5]']) for r in source}
for row in rows:
 for t in row['tasks']:
  t['selected_errors']={m:raw[t['task'],m] for m in row['selected']} if row['selected'] else None
payload={'source_revision':'36515169f0e3db56f701f9530c9f236dfed9380f','summary':json.loads((root/'results/summary.json').read_text()),'records':rows,'taxonomy':json.loads((root/'data/model_types.json').read_text())}
body=(json.dumps(payload,separators=(',',':'),allow_nan=False)+'\n').encode()
(root/'website/data.json').write_bytes(body)
(root/'website/data-pin.json').write_text(json.dumps({'sha256':hashlib.sha256(body).hexdigest()})+'\n')
(root/'website/UPSTREAM_LICENSE.txt').write_bytes((root/'licenses/UPSTREAM_LICENSE').read_bytes())
print('Projected',len(rows),'source-bound selections')
