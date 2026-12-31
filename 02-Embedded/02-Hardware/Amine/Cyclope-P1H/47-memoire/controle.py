from pathlib import Path
import sys,csv,re
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def get(n,count):
 log=Path(n+'H47.log').read_text()
 assert 'Total elapsed time' in log and not re.search('error:|failed|not found|singular matrix',log,re.I)
 x=lire(n+'H47',count)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=x[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(x)
 return x
for n,count,k in [('nor',216,'order'),('nand',288,'option')]:
 a=get(n,count)
 for i in range(3):
  b=[r for r in a if int(r[k])==i]
  for e in range(count//36):
   z=[r for r in b if int(r['event'])==e]
   assert len(z)==12
   print(n,i,e,*[sum(r[m]>.5 for r in z) for m in ['init','avant','apres','valide']+(['kill'] if n=='nand' else [])],round(max(r['pic'] for r in z),4),round(max(r.get('courant',0) for r in z)*1000,3))
a=get('vie',66)
for i in range(11):
 z=[r for r in a if int(r['scene'])==i]
 assert len(z)==6
 print('vie',i,*[sum(r[m]>.5 for r in z) for m in ['marche','pendant','fin','reset','retour']],*[round(fn(r['duree'] for r in z),6) for fn in (min,max)],round(max(r['pre'] for r in z),3))
a=get('stop',144)
for i in range(3):
 for j in range(8):
  z=[r for r in a if int(r['mode'])==i and int(r['test'])==j]
  assert len(z)==6
  print('stop',i,j,*[round(min(r[m] for r in z)*scale,4) for m,scale in [('hold',1e6),('arret',1e6),('marge',1),('mprior',1)]],*[round(max(r[m] for r in z)*1000,3) for m in ['ir','mos']])
a=get('panne',96)
for j in range(8):
 z=[r for r in a if int(r['panne'])==j]
 assert len(z)==12
 print('panne',j,*[sum(r[m]>.5 for r in z) for m in ['init','avant','apres','valide','kill']],round(max(r['pic'] for r in z),4))
a=get('front',96)
for rg in [.1,330,1000,2200]:
 for i in range(4):
  z=[r for r in a if int(r['front'])==i and abs(float(r['rg'])-rg)<1e-4]
  assert len(z)==6
  print('front',rg,i,round(min(r['low'] for r in z),4),round(max(r['dessus'] for r in z),4),round(max(r['mos'] for r in z)*1000,3),round(min(r['hold'] for r in z)*1e6,3),round(min(r['gate'] for r in z),3),round(max(r['stable'] for r in z)*1e3,4))
a=get('precision',96)
for rg in [.1,330,1000,2200]:
 z=[r for r in a if abs(float(r['rg'])-rg)<1e-4]
 assert len(z)==24
 print('precision',rg,round(min(r['low'] for r in z),4),round(max(r['dessus'] for r in z),4),round(max(r['mos'] for r in z)*1000,3),round(min(r['gate'] for r in z),3),round(max(r['stable'] for r in z)*1e3,4))
b=get('controle',24)
for rg in [.1,1000]:
 z=[r for r in b if abs(float(r['rg'])-rg)<1e-4]
 assert len(z)==12
 def ecart(k):
  def val(r):
   p,=[o for o in a if all(o[l]==r[l] for l in ['front','corner','rg'])]
   return abs(p[k]-r[k])
  return max(map(val,z))
 print('controle',rg,round(min(r['low'] for r in z),4),round(max(r['dessus'] for r in z),4),round(max(r['mos'] for r in z)*1000,3),round(min(r['gate'] for r in z),3),*[round(ecart(k)*1000,4) for k in ['low','dessus','mos','gate']])
def select(n,**filters):
 with open(n+'.csv') as f:
  return [r for r in csv.DictReader(f,delimiter=';') if all(int(r[k]) in options for k,options in filters.items())]
def check(rows,n,k,high):
 assert len(rows)==n and all((float(r[k])>.5)==high for r in rows),(n,k,high)
check(select('nor',order=[1],event=[0]),12,'apres',False)
check(select('nand',option=[0],event=[0]),12,'apres',True)
z=select('nand',option=[0],event=[1,2,3])
check(z,36,'avant',True)
check(z,36,'apres',False)
check(select('vie',scene=[4,5,6,9]),24,'marche',False)
check(select('vie',scene=[8]),6,'retour',False)
check(select('vie',scene=[1,2,7]),18,'fin',False)
check(select('panne',panne=[2,4,5]),36,'apres',True)
print('Contrôles des succès et des échecs attendus effectués')
