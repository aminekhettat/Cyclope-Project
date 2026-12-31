"""Vérification analytique indépendante des bancs simplifiés H11."""
from pathlib import Path
import math,csv,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def get(n,k):
 assert not any(w in Path(n+'.log').read_text().lower() for w in ['failed','error:','warning:'])
 return lire(n,k)
def store(n,rows):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
for name,size in [('buckH11',54),('discontinuH11',24)]:
 rows=get(name,size)
 for r in rows:
  m=int(r['topology']);p=int(r['point']);c=int(r.get('corner',0))
  v=(5.25,5,4.75)[p//2];u=(3.52,4.2)[p%2];i=float(r.get('load',.32))
  di=u*(v-u)/v/((1,1.5,1)[m]*(.8,1,1.2)[c]*(1.35,1.5,1.65)[c])
  peak=math.sqrt(2*i*di) if name.startswith('dis') and di>2*i else i+di/2
  assert abs(r['mean']-i)<.001 and abs(r['peak']-peak)<.001,(r,peak)
  r.update(vin=v,vsys=u,delta_ccm=di,p_cu_mW=r['lrms']**2*(70,110,70)[m])
 store(name,rows)
 for j in sorted({t['topology'] for t in rows}):
  g=[r for r in rows if r['topology']==j and float(r.get('load',.32))==.32]
  print(name,j,'creux négatifs',sum(r['valley']<-.001 for r in g),'/',len(g),'max',[(k,round(max(r[k] for r in g),5)) for k in ('peak','lrms','p_cu_mW','outpp','inpp','irms') if k in g[0]])
rows=get('sourceH11',486)
for r in rows:
 p,j,q=[int(r[k]) for k in ('port','setting','operating')]
 v=(4.75,5,5.25)[p//3];z=(.15,.4,.75)[p%3];eff=(.8,.9)[q//3]
 vd=(4.416,4.6,4.784)[q%3]
 R=(4700,6190,2000)[j//3];k=(2250,2500,2750)[j%3]
 ilim=k/(R*(1.01,1,.99)[j%3])
 a=v-.0005*z
 need=(a-math.sqrt(a*a-4*z*1.354/eff))/(2*z)
 imax=max(0,(a-vd)/z)
 predicted=min(imax,need,ilim)
 assert abs(r['current']-.0005-predicted)<.00002 and abs(r['ceiling']-ilim)<.00001
 assert abs(r['watts']-eff*predicted*(a-z*predicted))<.0002
 r.update(ohm=R,source_V=v,chemin_ohm=z,VINDPM=vd,rendement=eff,etat='cible' if predicted==need else 'tension' if predicted==imax else 'courant')
store('sourceH11',rows)
for ohm in (4700,6190,2000):
 g=[r for r in rows if r['ohm']==ohm]
 print(ohm,len(g),'limites mA',round(min(r['ceiling'] for r in g)*1000,3),round(max(r['ceiling'] for r in g)*1000,3),[(k,sum(r['etat']==k for r in g)) for k in ('cible','tension','courant')])
rows=get('ceH11',24)
for r in rows:
 assert r['granted']<.4
store('ceH11',rows)
for j in sorted({r['pull'] for r in rows}):
 g=[r for r in rows if r['pull']==j]
 print('CE',j,'haut à SYS=1 V',sum(r['at1v']>=.78 for r in g),'rétabli fin',sum(r['restored']>=.78 for r in g),'sur',len(g),'max bas V',max(r['granted'] for r in g))
rows=get('pmidH11',54)
store('pmidH11',rows)
pairs={}
for r in rows:
 pairs.setdefault((r['path'],r['edge'],r['bulk']),{})[r['bypass']]=r['pkpk']
assert len(pairs)==27
for j in ['0','1']:
 g=[r for r in rows if r['bypass']==j]
 print('PMID',j,'V min max pire crête à crête',min(r['vmin'] for r in g),max(r['vmax'] for r in g),max(r['pkpk'] for r in g))
print('PMID améliorés',sum(p['1']<p['0'] for p in pairs.values()),'sur 27')
