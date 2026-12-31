import csv,sys,math
from pathlib import Path
sys.path.insert(0,'../05-verrou')
from resultats import lire
def serie(n,N):
 a=lire(n ,N)
 log=Path(n+'.log').read_text()
 assert 'Total elapsed time:' in log and 'failed' not in log.lower() and 'not found' not in log.lower()
 assert all(len(x)==len(a[0]) and all(math.isfinite(float(y)) for k,y in x.items() if k!='banc') for x in a)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
 return a
def sel(a,**keys):
 b=[x for x in a if all(float(x[k])==v for k,v in keys.items())]
 assert b
 return b
a=serie('autonomie105',180)
for r in a:
 assert abs((1-r['fin'])*float(r['capacite'])*.8-2*r['amp'])<1e-4,r
 r['deux_heures']=int(r['fin']>0 and r['minsys']>3.116 and r['duree']>=7199.99)
for p in range(5):
 for i in [0,.04,.08]:
  cases=sel(a,profil=p,repos=i)
  admissible=[c for c in (.4,.6,.8,1.2) if all(x['deux_heures'] for x in sel(cases,capacite=c))]
  print(p,int(i*1000),'mA en plus, passages',sum(r['deux_heures'] for r in cases),'/12 capacité commune mAh',round(min(admissible)*1000) if admissible else 'aucune')
for r in a:
 u=float(r['fin'])
 def tension(q):
  for (x,y),(xx,yy) in zip(t,t[1:]):
   if q<=xx:return y+max(0,q-x)*(yy-y)/(xx-x)
  return 4.2
 t=[(0,3.10),(.1,3.43),(.3,3.62),(.65,3.81),(1,4.2)]
 oc=tension(u)
 pred=(oc+math.sqrt(oc**2-4*(float(r['resistance'])+.12)*.32*3.7))/2
 assert abs(pred-r['minsys'])<.002,(pred,r)
assert any(x['deux_heures'] for x in a) and not all(x['deux_heures'] for x in a)
