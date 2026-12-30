import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
def save(nom,data):
 with open(nom+'.csv','w') as f:
  w=csv.DictWriter(f,data[0],delimiter=';');w.writeheader();w.writerows(data)
a=lire('sequence',96)
for x in a:
 x['coef']=1+.5*((int(x['point'])//2)%3)
 x['ordre']=x['debut_io']<x['debut_a']<x['debut_d']<x['fin_d']<x['fin_a']<x['fin_io']
 x['regulation']=1.425<=x['dvdd']<=1.575 and 2.6<=x['avdd']<=3 and 1.71<=x['logique']<=3
 for k in (210,147,100):x['marge_mA_'+str(k)]=round(25230/(1.01*k)**1.016-1000*x['demande'],3)
save('sequence',a)
for c in [1,1.5,2]:
 d=[x for x in a if x['coef']==c]
 print(c,max(x['demande'] for x in d),min(x['dvdd'] for x in d),min(x['avdd'] for x in d),sum(x['ordre'] for x in d),sum(x['regulation'] for x in d),*[min(x['marge_mA_'+str(k)] for x in d) for k in (210,147,100)])
d=lire('defaut',36)
save('defaut',d)
for i in range(4):
 e=[x for x in d if int(x['panne'])==i]
 print(i,sum(x['coupure']>.5 for x in e),max(x['pic'] for x in e),max(x['energie'] for x in e))
for i in (0,1,2):
 e=[x for x in d if int(x['panne'])==1 and int(x['choix'])==i]
 print(i,min(x['courant'] for x in e),max(x['courant'] for x in e),max(x['energie'] for x in e))
b=lire('fin',32)
save('fin',b)
def cle(x):return x['vio'],x['rail'],int(x['point'])%2,int(x['point'])>(5 if x['banc']=='sequence' else 1)
ref={cle(x):x for x in a if x['coef']==1.5}
for k in ('demande','dvdd','avdd','debut_d'):
 print('delta',k,max(abs(x[k]-ref[cle(x)][k]) for x in b))
b=lire('interne',48)
save('interne',b)
for c in [0,1,2]:
 e=[x for x in b if (int(x['point'])//2)%3==c]
 print('interne',c,max(x['demande'] for x in e),min(x['logique'] for x in e),min(x['avdd'] for x in e))
assert all(x['ordre'] and x['regulation'] and x['marge_mA_100']>0 for x in a)
assert all(x['debut_io']<x['debut_a']<x['fin_a']<x['fin_io'] and 1.71<=x['logique']<=3 and 2.6<=x['avdd']<=3 and x['demande']<.232 for x in b)
