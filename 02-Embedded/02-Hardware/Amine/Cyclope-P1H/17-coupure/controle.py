"""Relecture des mesures et des temps de perte et de rétablissement."""
import csv,sys
from pathlib import Path
import numpy as np
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def save(n,rows):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
def read(n,k):
 text=Path(n+'.log').read_text()
 assert 'Total elapsed time' in text and 'tolerance relaxed' not in text and '\tfailed' not in text
 return lire(n,k)
d=read('diodeH17',18)
for r in d:
 r['ron']=(3.3-r['run'])/float(r['amp'])-.08
 assert .07<r['ron']<.13 and r['ston']>3
 r['retour_3V2']=int(r['resume']>3.2)
 r['limite']=int(max(r['peak'],r['reverse'])<=2.5)
save('diodeH17',d)
print('LM diode',min(r['ron'] for r in d),max(r['ron'] for r in d),sum(r['limite']==0 for r in d),'dépassements')
s=read('sourceH17',24)
for r in s:
 assert abs(float(r['amp'])-r['forward'])<.002
 r['tenue']=int(r['hold']>=3)
 r['limite']=int(r['reverse']<=2.5)
save('sourceH17',s)
for j in '01':
 for k in '012':
  g=[r for r in s if r['lm']==j and r['lost']==k]
  print('Source LM',j,'perte',k,'min départ / maintien, pic inverse',*[round(f(r[x] for r in g),4) for f,x in ((min,'run'),(min,'hold'),(max,'reverse'))])
a=read('communH17',48)
b=Path(sys.argv[1]).read_bytes()
off=b.index('Binary:\n'.encode('utf-16le'))+16
h=b[:off].decode('utf-16le')
names=[l.split()[1][2:-1].lower() for l in h.split('Variables:\n')[1].splitlines() if l.startswith('\t')][1:]
ar=np.frombuffer(b,offset=off,dtype=[('t','<f8'),('v','<f4',(len(names),))])
for r,z in zip(a,np.split(ar,np.where(np.diff(np.abs(ar['t']))<0)[0]+1),strict=True):
 t=np.abs(z['t'])*1e6
 assert t[-1]>5499 and 1.425<r['init']<1.575 and 3<=r['initial']<=3.6
 x=dict(zip(names,z['v'].T))
 mask=(t>=2100)&(t<5000)
 def first(q):
  ii=np.flatnonzero(mask&q)
  return float(t[ii[0]]-2100) if len(ii) else ''
 r['t3_us']=first(x['esp']<3)
 r['tio_us']=first(x['io']<.1)
 r['ta_us']=first(x['ana']<.1)
 r['td_us']=first(x['core']<.1)
 r['ctrl']=int(r['espmin']>=3 and r['valid']>=1.425 and r['validio']>=2.7 and r['valida']>=2.6)
 r['rst50']=int(r['hold']>=3)
 r['inverse']=max(r[k] for k in ('inv','inva','invd'))
 r['arret']=int(max(r[k] for k in ('offd','offa','offio','newio','newa','newd'))<.1 and all(r[k]!='' for k in ('td_us','ta_us','tio_us')) and r['td_us']<r['ta_us']<r['tio_us'])
 r['filtre']=int(r['ctrl'] and r['arret'] and r['rst50'] and r['inverse']<.3 and r['back']<.3 and max(r['injod'],r['injdvp'])<1e-6)
 if r['response']=='5' and r['peak']=='0.5' and r['fault']=='1':
  k=np.flatnonzero(mask)
  sel=np.unique(np.searchsorted(t,2100+np.r_[np.arange(0,100,.25),np.arange(100,1900,5)]))
  save('trace'+r['topology'],[dict(us=round(t[i]-2100,4),**{n:float(v[i]) for n,v in x.items()}) for i in sel])
save('communH17',a)
for j in '0123':
 for f in '01':
  g=[r for r in a if r['topology']==j and r['fault']==f]
  print('topo',j,'défaut',f,'ctrl rst50 arrêt filtre',*[sum(r[k] for r in g) for k in ('ctrl','rst50','arret','filtre')], 'max mA OD DVP',*[round(1000*max(r[k] for r in g),3) for k in ('injod','injdvp')])
z=read('zxH17',6)
for r in z:
 assert abs(r['drop']-float(r['setting'])*float(r['amp']))<1e-6
 assert abs(r['sensed']-float(r['amp']))<1e-6
save('zxH17',z)
print('ZX',len(z),'cas de pente et polarité')
