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
a=get('logiqueH12',36)
save('logiqueH12',a)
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
z=get('ensembleH12',48)
for r in z:
 j=int(r['scene']);i=int(r['edge'])
 t=.65+(.10584,.13926,.17547)[i]
 expected={0:0,1:0,2:1.65-t,3:.89-t,4:0,5:.65+(1.5074,1.9834,2.4991)[i]-t,6:.89-t,7:0}[j]
 r['attente_s']=round(expected,6)
 r['bon']=int(abs(r['total']-expected)<.002 and r['pre']<.1 and r['closed']<.1 and r['new']>.9 and (r['user']>.9)==(j in (2,3,5,6)) and (r['incident']>.9)==(j in (2,5)))
save('ensembleH12',z)
print('Ensemble',sum(t['bon'] for t in z),'sur',len(z))
print('Echecs',[(r['scene'],r['edge'],r['bias'],round(r['total'],5),r['attente_s']) for r in z if not r['bon']][:10])
print('EN repos maximal',max(r['offvolts'] for r in z))
a=get('filtreH12',96)
for r in a:
 v=3.16 if int(r['corner'])<4 else 4.8
 r['bon']=int(r['low']<.15*v and r['high']>.75*v and r['bounce']<.35*v and r['held']<.15*v and r['ready']>.75*v)
save('filtreH12',a)
for R in ('39000','47000'):
 for c in sorted({r['eff'] for r in a},key=float):
  g=[r for r in a if r['resistance']==R and r['eff']==c]
  print(R,c,'bons',sum(r['bon'] for r in g),'sur',len(g))
z=get('corrigeH12',48)
for r in z:
 j=int(r['scene']);i=int(r['edge'])
 t=.65+(.10584,.13926,.17547)[i]
 expected={0:0,1:0,2:1.65-t,3:.89-t,4:0,5:.65+(1.5074,1.9834,2.4991)[i]-t,6:.89-t,7:0}[j]
 r['attente_s']=round(expected,6)
 r['bon']=int(abs(r['total']-expected)<.002 and r['pre']<.1 and r['closed']<.1 and r['new']>.9 and (r['user']>.9)==(j in (2,3,5,6)) and (r['incident']>.9)==(j in (2,5)))
save('corrigeH12',z)
print('Corrigé',sum(t['bon'] for t in z),'sur',len(z))
print('Echecs',[(r['scene'],r['edge'],r['bias'],round(r['total'],5),r['attente_s']) for r in z if not r['bon']][:10])
print('EN repos maximal',max(r['offvolts'] for r in z))
a=get('rampesH12',64)
for r in a:r['ok']=int(max(r['up'],r['down'])<.97 and r['high']>=1.2 and r['off']<.4)
save('rampesH12',a)
for j in ('0','1'):
 g=[r for r in a if r['ratio']==j]
 print('Pont',j,'bons',sum(r['ok'] for r in g),'sur',len(g),'up down high off',max(r['up'] for r in g),max(r['down'] for r in g),min(r['high'] for r in g),max(r['off'] for r in g))
z=get('retenuH12',48)
for r in z:
 j=int(r['scene']);i=int(r['edge'])
 t=.65+(.10584,.13926,.17547)[i]
 expected={0:0,1:0,2:1.65-t,3:.89-t,4:0,5:.65+(1.5074,1.9834,2.4991)[i]-t,6:.89-t,7:0}[j]
 r['attente_s']=round(expected,6)
 r['bon']=int(abs(r['total']-expected)<.002 and r['pre']<.1 and r['closed']<.1 and r['new']>.9 and (r['user']>.9)==(j in (2,3,5,6)) and (r['incident']>.9)==(j in (2,5)))
save('retenuH12',z)
print('Retenu',sum(t['bon'] for t in z),'sur',len(z))
print('Echecs',[(r['scene'],r['edge'],r['bias'],round(r['total'],5),r['attente_s']) for r in z if not r['bon']][:10])
print('EN repos maximal',max(r['offvolts'] for r in z))
a=get('partageH12',144)
for r in a:
 v=3.16 if int(r['corner'])<4 else 4.8
 r['bon']=int(r['low']<.15*v and r['high']>.75*v and r['bounce']<.35*v and r['held']<.15*v and r['ready']>.75*v)
save('partageH12',a)
for R in ('30100','39000','47000'):
 for c in sorted({r['eff'] for r in a},key=float):
  g=[r for r in a if r['resistance']==R and r['eff']==c]
  print(R,c,'bons',sum(r['bon'] for r in g),'sur',len(g))
z=get('communH12',48)
for r in z:
 j=int(r['scene']);i=int(r['edge'])
 t=.65+(.10584,.13926,.17547)[i]
 expected={0:0,1:0,2:1.65-t,3:.89-t,4:0,5:.65+(1.5074,1.9834,2.4991)[i]-t,6:.89-t,7:0}[j]
 r['attente_s']=round(expected,6)
 r['bon']=int(abs(r['total']-expected)<.002 and r['pre']<.1 and r['closed']<.1 and r['new']>.9 and (r['user']>.9)==(j in (2,3,5,6)) and (r['incident']>.9)==(j in (2,5)))
save('communH12',z)
print('Commun',sum(t['bon'] for t in z),'sur',len(z))
print('Echecs',[(r['scene'],r['edge'],r['bias'],round(r['total'],5),r['attente_s']) for r in z if not r['bon']][:10])
print('EN repos maximal',max(r['offvolts'] for r in z))
