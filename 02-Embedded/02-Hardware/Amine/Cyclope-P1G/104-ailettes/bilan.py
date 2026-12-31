import sys,csv
from pathlib import Path
sys.path.insert(0,'../05-verrou')
from resultats import lire
a=lire('nervures104',240)
assert 'Total elapsed time' in Path('nervures104.log').read_text()
orig=lire('../69-cadrage/cadence69',216)
for r in a:
 p=int(r['profil'])
 t,c,i=[(.008,.015,.005),(.008,.015,.02),(.02,.04,.02),(.02,.04,.02),(.08,.08,.02)][p]
 period=.1 if p==3 else .2
 amp=(c*.2+t*.32+(period-c-t)*i)/period
 assert abs(r['moyenne']-amp)<1e-6 and abs(r['fps']-1/period)<.001 and abs(r['energie']-amp*7.4)<.00001
 assert abs(r['tmax']-max(r['pic'],r['dos']))<.0001
 if r['amb']!='30' and r['version']=='0' and r['support']=='20' and r['h']=='8':
  old=next(x for x in orig if x['amb']==r['amb'] and float(x['capture'])==c and float(x['tx'])==t and float(x['waitamp'])==i and x['mode']==str(2 if p==3 else 1))
  assert abs(old['pic']-r['pic'])<.001
 r['marge_nominale']=37.35-r['pic']
 r['marge_basse']=35.56-r['pic']
 r['marge_surface']=42-r['tmax']
with open('profils.csv','w') as f:
 w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
for p in range(5):
 for v in range(4):
  b=[r for r in a if int(r['profil'])==p and int(r['version'])==v and r['amb']=='35']
  assert len(b)==4
  print(p,v,'mA',round(1000*b[0]['moyenne'],3),'°C',*[round(fn(r['tmax'] for r in b),3) for fn in (min,max)],'nominal',sum(r['marge_nominale']>0 for r in b),'/4')
# Par linéarité de chaque nœud à charge thermique constante, isoler la contribution
# PCB et batterie par deux profils de référence puis contrôler les trois autres.
import itertools
with open('limites.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('version ambiance seuil fps repos_mA tx_ms capture_max_ms'.split())
 for ver,amb,seuil,fps,idle,tx in itertools.product(range(4),(25,30,35),(35.56,37.35,42),(5,10),(.005,.02),(.008,.02)):
  limites=[]
  for h,sp in itertools.product((8,13),(20,80)):
   b=sorted([r for r in a if int(r['amb'])==amb and int(r['version'])==ver and int(r['h'])==h and int(r['support'])==sp],key=lambda r:r['profil'])
   assert len(b)==5
   def powers(c,t,i,rate):
    wait=1/rate-c-t
    m=(c*.2+t*.32+wait*i)*rate
    q=.22*(c*.2**2+t*.32**2+wait*i*i)*rate
    return 3.7*m-q,q
   def temp(c,t,i,rate):
    x,y=powers(c,t,i,rate)
    return amb+x*k1+y*k2
   x,y=powers(.015,.008,.005,5)
   u,v=powers(.08,.08,.02,5)
   for key in ('face','dos','pic'):
    z=b[0][key]-amb;g=b[4][key]-amb
    k1=(z*v-y*g)/(x*v-u*y);k2=(x*g-u*z)/(x*v-u*y)
    for r,args in zip(b[1:4],[(.015,.008,.02,5),(.04,.02,.02,5),(.04,.02,.02,10)]):
     assert abs(temp(*args)-r[key])<.002
    # Le maximum de deux nœuds peut changer de branche hors des cinq profils.
    t0=temp(0,tx,idle,fps)
    t1=temp(.01,tx,idle,fps)
    limites.append(min(1/fps-tx,.01*(seuil-t0)/(t1-t0)))
  w.writerow([ver,amb,seuil,fps,int(idle*1000),int(tx*1000),round(min(limites)*1000,3) if min(limites)>0 else 'aucune marge'])
