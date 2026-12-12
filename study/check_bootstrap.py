"""Post-result verification of the registered conditional bootstrap calculation."""
import json
import math
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parents[1]
r=json.loads((root/'results/records.json').read_text())
s=json.loads((root/'results/summary.json').read_text())
i={(v['base'],v['policy']):v['excess'] for v in r if v['budget']==3}
bases=sorted({b for b,p in i})
d=[i[b,'omega_nearest']-i[b,'global'] for b in bases]
rng=np.random.default_rng(20261213)
boot=[]
for _ in range(10000):
    sample=rng.integers(0,len(bases),size=len(bases))
    boot.append(math.fsum(d[int(j)] for j in sample)/len(sample))
ci=np.quantile(boot,[.025,.975])
assert np.allclose(ci,s['primary']['paired_base_bootstrap_95'],rtol=1e-11,atol=1e-12)
print('Independent scalar resample means reproduce registered bootstrap interval',ci)
