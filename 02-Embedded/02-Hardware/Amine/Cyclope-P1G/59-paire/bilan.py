import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
a=lire('esd59',96)
with open('mesures.csv','w') as f:
 w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
for j in range(3):
 b=[x for x in a if int(x['path59'])==j]
 for p in ['1','-1']:
  c=[x for x in b if x['pol']==p and x['imax']=='5']
  print(j,p,*[round(max(x[k] for x in c),2) for k in ('peak','bounce','plat')])
for x in a:
 assert abs(x['plat']-((9+float(x['imax'])) if x['pol']=='1' else (-2-float(x['imax']))))<.2,x
p=lire('paire59',72)
with open('signaux.csv','w') as f:
 w=csv.DictWriter(f,p[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(p)
for rev in ('58','59'):
 for sens in ('0','1'):
  c=[x for x in p if x['rev']==rev and x['sens']==sens]
  assert len(c)==18
  print(rev,sens,*[round(max(x[k] for x in c),5) for k in ('ecart','commun')])
