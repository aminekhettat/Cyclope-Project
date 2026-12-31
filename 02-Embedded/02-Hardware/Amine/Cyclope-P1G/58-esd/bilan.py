import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
a=lire('esd58',160)
with open('mesures.csv','w') as f:
 w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
for j in range(5):
 b=[x for x in a if int(x['path58'])==j]
 for p in ['1','-1']:
  c=[x for x in b if x['pol']==p and x['imax']=='5']
  print(j,p,*[round(max(x[k] for x in c),2) for k in ('peak','bounce','plat')])
for x in a:
 assert abs(x['plat']-((9+float(x['imax'])) if x['pol']=='1' else (-2-float(x['imax']))))<.2,x
s=lire('partage58',64)
with open('partage.csv','w') as f:
 w=csv.DictWriter(f,s[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(s)
for frac in ['0','0.1','0.3','1']:
 print(frac,*[max(x[k] for x in s if x['frac']==frac) for k in ('excursion','cmd','masse')])
