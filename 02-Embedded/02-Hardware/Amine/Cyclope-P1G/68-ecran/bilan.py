import csv,sys,os
sys.path.insert(0,'../05-verrou')
from resultats import lire
a=lire('ecran68',96)
os.chdir('../65-tempe')
ref=lire('budget65',208)
os.chdir('../68-ecran')
with open('mesures.csv','w') as f:
 w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
for r in a:
 if float(r['gap'])==0 and float(r['ibat']) in [.06,.25]:
  x,=[x for x in ref if x['face']=='1' and all(x[k]==r[k] for k in ['ibat','amb','h','support'])]
  assert abs(x['pic']-r['pic'])<.01
for i in sorted(set(r['ibat'] for r in a),key=float):
 for g in sorted(set(r['gap'] for r in a),key=float):
  rows=[r for r in a if r['ibat']==i and r['gap']==g and r['amb']=='35']
  assert len(rows)==4
  print(i,g,*[round(max(r[k] for r in rows),2) for k in ['face','panneau','accu','carte']],sum(r['face']<37.35 for r in rows))
