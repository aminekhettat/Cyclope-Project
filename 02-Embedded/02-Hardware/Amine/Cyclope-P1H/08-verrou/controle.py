from pathlib import Path
import numpy as np,csv,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def save(n,a):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
def get(n,k):
 text=Path(n+'.log').read_text().lower()
 assert all(i not in text for i in ('failed','error:','warning:'))
 return lire(n,k)
a=get('relacheH08',24)
for t in a:
 v=(3,3.7,4.8)[int(t['corner'])]
 t['repos']=min(t['blocked'],t['inhibit'])/v
 t['enfonce']=max(t['allowed'],t['next'])/v
 t['ok']=int(t['repos']>=.8 and t['enfonce']<=.3 and t['held']<.1 and t['armed']>.9)
 t['delai_ms']=round((t['wait1']-.06)*1000,3)
 t['nouveau_ms']=round((t['wait2']-.21)*1000,3)
save('relacheH08',a)
for r in (47000,1e12):
 for i in (0,1e-6,5e-6,10e-6):
  x=[t for t in a if float(t['rp'])==r and float(t['leakage'])==i]
  print('PB',r,'fuite µA',i*1e6,'bons sur 3',sum(t['ok'] for t in x),'ratio min',round(min(t['repos'] for t in x),3))
print('Délais ms',min(t['delai_ms'] for t in a),max(t['delai_ms'] for t in a))
a=get('verrouH08',36)
save('verrouH08',a)
raw=Path(sys.argv[1]).read_bytes()
off=raw.index('Binary:\n'.encode('utf-16le'))+16
h=raw[:off].decode('utf-16le')
names=[l.split()[1] for l in h.split('Variables:\n')[1].splitlines() if l.startswith('\t')][1:]
assert len(names)==5
ar=np.frombuffer(raw,offset=off,dtype=[('t','<f8'),('v','<f4',(5,))])
runs=np.split(ar,np.where(np.diff(np.abs(ar['t']))<0)[0]+1)
assert len(runs)==36
cases=['USB seul','Maintenu au départ','Arrêt normal','Défaut sous masque KILL','Défaut avant tSP','Coincé après départ','Coincé au départ','Arrêt forcé en marche','Impulsion 35 ms','Second appui court','Rebonds et sous-tension','ROM vierge']
rows=[]
for line,data in zip(a,runs):
 t=np.abs(data['t'])
 assert t[-1]>=4.599
 scene=int(line['scene']);i=int(line['edge'])
 sp=(.10584,.13926,.17547)[i];lp=(1.5074,1.9834,2.4991)[i]
 expected={0:[],1:[],2:[.2+sp,.98],3:[.2+sp,.43],4:[],5:[.2+sp,.2+lp],6:[],7:[.2+sp,.95+lp],8:[],9:[.2+sp],10:[.2+sp,.7],11:[.2+sp]}[scene]
 if len(expected)%2==0:expected=expected+[4.1+sp]
 for n in ('raw','gate','guard'):
  q=data['v'][:,names.index('V('+n+')')]>.5
  tr=t[1:][np.diff(q)]
  assert not q[0]
  ok=int(len(tr)==len(expected) and all(abs(u-v)<.002 for u,v in zip(tr,expected)))
  rows.append(dict(scene=scene,description=cases[scene],coin=i,option=n,conforme=ok,attendu_s=' '.join(f'{v:.5f}' for v in expected),observe_s=' '.join(f'{v:.6f}' for v in tr)))
save('transitions',rows)
for n in ('raw','gate','guard'):
 v=[t for t in rows if t['option']==n]
 print(n,'conformes sur 36',sum(t['conforme'] for t in v),'écarts',sorted(set(t['scene'] for t in v if not t['conforme'])))
for n,N in [('rebondsH08',24),('retourH08',45)]:
 v=get(n,N)
 for t in v:
  supply=(3,3.7,4.8)[int(t['corner'])]
  t['rearme_bas']=int(t['minimum']<.15*supply)
  t['bon']=int(t['bounce']<.1 and t['valid']>.9 and t['keymin']<.3*supply and t['recovered']>.9 and t['rearme_bas'])
 save(n,v)
 for value in sorted({float(t.get('eff',t.get('capacity'))) for t in v}):
  group=[t for t in v if float(t.get('eff',t.get('capacity')))==value]
  print(n,value,len(group),'bons',sum(t['bon'] for t in group),'rebond accepté',sum(t['bounce']>.5 for t in group),'réarmement insuffisant',sum(1-t['rearme_bas'] for t in group))
z=get('ensembleH08',24)
for r in z:
 j=int(r['scene']);i=int(r['edge'])
 t=.65+(.10584,.13926,.17547)[i]
 expected={0:0,1:0,2:1.65-t,3:.89-t,4:0,5:.65+(1.5074,1.9834,2.4991)[i]-t,6:.89-t,7:0}[j]
 r['attente_s']=round(expected,6)
 r['bon']=int(abs(r['total']-expected)<.002 and r['pre']<.1 and r['closed']<.1 and r['new']>.9 and (r['user']>.9)==(j in (2,3,5,6)) and (r['incident']>.9)==(j in (2,5)))
save('ensembleH08',z)
print('Ensemble',sum(t['bon'] for t in z),'sur',len(z))
r=get('rampeH08',24)
save('rampeH08',r)
v=[t['duration']*1e6 for t in r if t['duration']>0]
print('Rampe, fenêtres possibles',len(v),'sur',len(r),'durée µs',min(v),max(v))
p=get('pontH08',24)
save('pontH08',p)
print('Pont, avant et après qualification V',max(t['startup'] for t in p),min(t['running'] for t in p))
