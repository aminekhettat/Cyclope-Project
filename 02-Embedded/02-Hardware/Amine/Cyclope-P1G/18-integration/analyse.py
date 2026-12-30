import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
a=lire('liaison18',120)
with open('liaison.csv','w') as f:
 w=csv.DictWriter(f,a[0],delimiter=';');w.writeheader();w.writerows(a)
for i in '01':
 for j in '01234':
  x=[r for r in a if r['local']==i and r['defaut']==j]
  vals=[r['pic'] for r in x if r['actif']=='0']
  print(i,j,round(max(vals),3),sum(v>.4 for v in vals),round(min(r['final'] for r in x if r['actif']=='1'),3))
