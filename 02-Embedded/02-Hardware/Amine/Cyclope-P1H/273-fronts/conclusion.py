"""Convergence des cas V1 et V2 à 10 pF avec fronts de 2 ns."""
from pathlib import Path
import hashlib,csv,re
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
log=Path('Fin.txt').read_text()
assert log.splitlines()[0]==hashlib.sha256(Path('Fin.cir').read_bytes()).hexdigest() and 'Total elapsed time:' in log
a=dict(re.findall(r'^(pic\d+(?:min|max)): .*?=([-+.eE0-9]+)',log,re.M))
assert len(a)==4
num=read('Pas')
assert len(num)==96
res=[]
for r in read('Amortissement'):
 k=r['Id']
 if k not in a:continue
 exact=float(r['Calcul_V']);fine=float(a[k])
 q,=[x for x in num if x['Cas']==k and x['Pas_ps']=='2.5']
 res.append([k,exact,r['Explicite_V'],fine,q['Trapezes_V'],float(r['Explicite_mV']),1000*(fine-exact),1000*(fine-float(q['Trapezes_V']))])
assert len(res)==4 and all(abs(r[-2])<abs(r[-3]) for r in res)
with open('Convergence.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Cas Calcul_V LT10ps_V LT2p5ps_V Trapezes2p5ps_V Delta10_mV Delta2p5_mV Delta_trap_mV'.split());w.writerows(res)
print('Max mV',*[max(abs(r[j]) for r in res) for j in [-3,-2,-1]])
