from pathlib import Path
import math,csv,hashlib,re
log=Path('Retour.txt').read_text()
assert log.startswith(hashlib.sha256(Path('Retour.cir').read_bytes()).hexdigest())
assert 'Total elapsed time:' in log and not re.search('ERROR|FAIL|WARNING',log,re.I)
vals={m[1]:float(m[2]) for m in re.finditer(r'^([abc]\d+): .*?=([-+.0-9eE]+)',log,re.M)}
assert len(vals)==192
out=[]
with open('Cas.csv') as f:
 rows=csv.reader(f,delimiter=';');head=next(rows)
 for row in rows:
  tag=row[0]
  rev,n,d,load,frac,cap,v,r,q=map(float,row[1:])
  a,b,c=[vals[p+tag] for p in 'abc']
  cap*=1e-6
  tau=cap/(1/r+1/q)
  u=(v-d)*q/(r+q)
  def rise(t):return u*(-math.expm1(-t/tau))
  # La source finit sa montée et sa descente en 100 µs.
  for x,t in ((a,.1),(b,1)):
   assert rise(t-.0001)-.00002<=x<=rise(t)+.00002,(row,x,rise(t))
  assert b*math.exp(-1/(cap*q))-.00002<=c<=(b+(v-d)*.0001/(r*cap))*math.exp(-.9999/(cap*q))+.00002
  out.append([*row,(v-d)*1e6/r,u,a,b,c])
with open('Resultats.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(head+'I_initial_uA Stationnaire_V A100ms_V A1s_V Apres1s_V'.split());w.writerows(out)
for rev in ['164','165']:
 group=[x for x in out if x[1]==rev]
 print(rev,[max(x[j] for x in group) for j in range(-5,0)])
assert len(out)==64
for a,b in zip(out[:32],out[32:]):
 assert a[2:7]==b[2:7] and a[-2]>b[-2]
