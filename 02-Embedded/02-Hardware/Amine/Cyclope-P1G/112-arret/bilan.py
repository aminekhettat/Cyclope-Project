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
a=serie('stop112',384)
for rd in (50,200):
 r=sel(a,fault=0,rd=rd)
 print('STOP sans défaut injecté, pilote',rd,'Ω',sum(x['active']<=.3*float(x['sys']) for x in r),'sur',len(r),'grille min V',round(min(x['haut'] for x in r),4))
for f in range(6):
 r=sel(a,fault=f,rd=50)
 print('Défaut',f,'sur',len(r),'repos, commande, libération, insertion réussis',*[sum(x[k]*s>=t*(4.4 if k=='plug' else float(x['sys'])) for x in r) for k,s,t in [('idle',1,.7),('active',-1,-.3),('release',1,.7),('plug',1,.7)]])
a=serie('pistes112',112)
print('Chute maximale à 5 mA en mV',max(x['chute'] for x in a)*1e3,'capacité maximale pF',max(x['capa'] for x in a))
for n,p in [('bat112',1.5),('v33112',.6)]:
 a=serie(n,72)
 print(n,p,'A, mV',*[f(x['chute'] for x in sel(a,pic=p))*1000 for f in (min,max)])
a=serie('bus112',60)
print('SCL montée ns',*[f(x['rise'] for x in a)*1e9 for f in (min,max)],'au-delà de 300 ns',sum(x['rise']>300e-9 for x in a))
a=serie('commande112',200)
for m in (0,3,5,7,8):
 for v in (1e8,1e4,1e3):
  b=sel(a,mode=m,fuite=v)
  print('mode',m,'fuite',v,'V pic, après SYS, marche min, fin max',*[round(f(x[k] for x in b),4) for f,k in zip([max,max,min,max],['pic','apres','marche','fin'])])
a=serie('froid112',80)
for v in (1e8,1e5,1e4,1e3,100):
 b=sel(a,fuite=v)
 print('SYS tardif, fuite Ω',v,'pic EN dès 1,6 V',round(max(x['viable'] for x in b),4),'cas ≥ 1,07 V',sum(x['viable']>=1.07 for x in b),'sur',len(b),'durée max µs',round(max(x['duree'] for x in b)*1e6,5))
a=serie('front112',24)
for v in (1e4,1e3,100):
 b=sel(a,fuite=v)
 for p in (1e-10,2.5e-11):
  c=sel(b,pas=p)
  print(v,'Ω',p,'s, pic V et durée ns',max(x['viable'] for x in c),max(x['duree'] for x in c)*1e9)
