import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
a=lire('superviseur',84)
for x in a:
 cas=int(x['cas'])
 x['conforme']=x['avant']<=.4 and (x['marche']>=1.2 if cas in (2,3,5) else x['marche']<=.4) and (x['apres']>=1.2 if cas==2 else x['apres']<=.4)
for m in ('0','1'):
 for i in range(7):
  b=[x for x in a if x['montage']==m and int(x['cas'])==i]
  print(m,i,sum(x['conforme'] for x in b),*[sum(x[k]>.4 for x in b) for k in ('avant','marche','apres','maxi')])
with open('superviseur.csv','w') as f:
 w=csv.DictWriter(f,a[0],delimiter=';');w.writeheader();w.writerows(a)
b=lire('ondulation',72)
with open('ondulation.csv','w') as f:
 w=csv.DictWriter(f,b[0],delimiter=';');w.writeheader();w.writerows(b)
for v in sorted(set(x['onde'] for x in b)):
 d=[x for x in b if x['onde']==v]
 print(v,len(d),sum(x['avant']>.4 for x in d))
c=lire('injection',108)
with open('injection.csv','w') as f:
 w=csv.DictWriter(f,c[0],delimiter=';');w.writeheader();w.writerows(c)
for i in ('0','1','2'):
 d=[x for x in c if x['choix']==i]
 print(i,len(d),sum(x['pic']>.4 for x in d),sum(x['reveil']>0 for x in d),max(x['pic'] for x in d),min(x['creux'] for x in d))
d=lire('protege',42)
for x in d:
 cas=int(x['cas'])
 x['conforme']=x['avant']<=.4 and (x['marche']>=1.2 if cas in (2,3,5) else x['marche']<=.4) and (x['apres']>=1.2 if cas==2 else x['apres']<=.4)
 if cas in (0,1,4,6):x['conforme'] &= x['maxi']<=.4
with open('protege.csv','w') as f:
 w=csv.DictWriter(f,d[0],delimiter=';');w.writeheader();w.writerows(d)
print(sum(x['conforme'] for x in d),max(x['avant'] for x in d),min(x['marche'] for x in d if int(x['cas']) in (2,3,5)))
