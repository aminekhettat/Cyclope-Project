from pathlib import Path
import math,csv,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def get(n,k):
 assert not any(w in Path(n+'.log').read_text().lower() for w in ['failed','error:','warning:'])
 return lire(n,k)
def save(n,rows):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
a=get('busH13',288)
for t in a:
 p=int(t['point']); v=(3,3.3,3.6)[p//3]; c=float(t['cb'])
 r=float(t['pull'])*(1.01,1,.99)[p//3]
 high=v-r*2e-6
 th=r*c*1e-12*math.log((high-.3*v)/(high-.7*v))
 assert abs(t['rise']-th)<2e-9,(th,t)
 t['min_ns']=20+.1*c
 t['niveaux']=int(t['lo']<=.42 and t['hi']>=.75*v and t['isink']<=.004)
 t['montee']=int(t['min_ns']<=1e9*t['rise']<=300)
 t['descente']=int(t['min_ns']<=1e9*t['fall']<=300)
 t['ok']=t['niveaux']*t['montee']*t['descente']
save('busH13',a)
for r in ['1500','2200','4700','10000']:
 g=[t for t in a if t['pull']==r]
 print(r,'ohms /72',[(k,sum(t[k] for t in g)) for k in ['niveaux','montee','descente','ok']])
 if r=='2200':
  for c in sorted({int(t['cb']) for t in g}):
   q=[t for t in g if int(t['cb'])==c]
   print(c,'pF ns montée max',round(max(t['rise'] for t in q)*1e9,2),'descente min/max',*[round(f(t['fall'] for t in q)*1e9,2) for f in (min,max)],'bons',sum(t['ok'] for t in q))
b=get('arretH13',90)
for t in b:
 t['cas']=['arrêt V33','arrêt BAT','pack absent BAT libre','pack absent BAT forcé bas','pack faible'][int(t['state'])]
 t['diodes_hypothese']=int(int(t['model'])>=3)
 t['injection_uA']=(0,1,5)[int(t['model'])%3]
save('arretH13',b)
for j in range(5):
 for clamp in (0,1):
  g=[r for r in b if int(r['state'])==j and r['diodes_hypothese']==clamp]
  print(g[0]['cas'],clamp,'max V33, BAT, min ligne, min IBAT mA',round(max(r['v33'] for r in g),4),round(max(r['cell'] for r in g),4),round(min(r['vbusline'] for r in g),4),round(min(r['ibat'] for r in g)*1000,4))
f=get('frontsH13',64)
for r in f:
 r['ok']=int(20+.1*float(r['cb'])<=r['fall']*1e9<=300 and r['lo']<=.42)
save('frontsH13',f)
for i in sorted(set(r['strength'] for r in f)):
 q=[r for r in f if r['strength']==i]
 print('courant',i,'A',sum(r['ok'] for r in q),'/16, plage ns',*[round(fn(r['fall']*1e9 for r in q),2) for fn in (min,max)])
c=get('vidangeH13',48)
for r in c:
 rx=1/(1/66570+1/(1.01*float(r['shunt'])))
 end=rx*(.6e-6+2*float(r['leak']))
 r['limite']=end
 for t,k in [(1,'v1'),(5,'v5'),(44.99,'v45')]:
  assert abs(end+(3.3-end)*math.exp(-t/(rx*float(r['capacity'])))-r[k])<.001
save('vidangeH13',c)
p=get('pgH13',108)
for r in p:
 r['mode']=['50 ohms','seuil 400 mV','PG ouvert'][int(r['test'])//4]
 r['fuite_uA']=(0,1,3,5)[int(r['test'])%4]
 assert r['peak']<.001
save('pgH13',p)
for data,field in [(c,'shunt'),(p,'pull')]:
 for mode in sorted(set(r.get('mode','fixe') for r in data)):
  for pull in sorted(set(r[field] for r in data),key=float):
   q=[r for r in data if r.get('mode','fixe')==mode and r[field]==pull]
   print(mode,pull,'max V1,V5,V45,SDA45',*[round(max(r[k] for r in q),4) for k in ('v1','v5','v45','data')])
# Départs successifs vus par le BQ25628, même si le second vise la jauge.
# Le délai se mesure après le dernier front, avant START ou START répété.
from itertools import product
zones=[]
for clock,scale,n,pause,kind in product([90000,100000,400000],[.9,1,1.1],[9,18,27],[2,5,68,100],['STOP','Sr']):
 hz=round(clock*scale)
 delay=1e6*n/hz+pause
 req=4.7 if hz<=100000 else 68
 zones.append(dict(cible_Hz=clock,reel_Hz=hz,cycles=n,attente_us=pause,type=kind,intervalle_us=round(delay,3),
                   ok=int(hz<=400000 and delay>=90 and pause>=req)))
save('departs',zones)
for hz in (90000,100000,400000):
 for p in (5,68,100):
  q=[t for t in zones if t['cible_Hz']==hz and t['attente_us']==p]
  print(hz,p,'us',sum(t['ok'] for t in q),len(q),'intervalle min',min(t['intervalle_us'] for t in q))
  if hz==90000:assert all(t['ok'] for t in q)
