from pathlib import Path
import numpy as np,csv,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def save(n,rows):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
for name,n in [('tiH15',6),('tripleH15',36)]:
 assert 'Total elapsed time' in Path(name+'.log').read_text() and 'failed' not in Path(name+'.log').read_text().lower()
 s=lire(name,n)
 if n==6:
  for r in s:
   assert abs(r['active']-float(r['v_out']))<.03
  save(name,s)
for name,n in [('tripleH15',36),('tlvH15',24)]:
 print(name)
 s=lire(name,n)
 assert 'Total elapsed time' in Path(name+'.log').read_text() and 'failed' not in Path(name+'.log').read_text().lower()
 b=(Path(sys.argv[1])/(name+'.raw')).read_bytes()
 off=b.index('Binary:\n'.encode('utf-16le'))+16
 names=[l.split()[1][2:-1] for l in b[:off].decode('utf-16le').split('Variables:\n')[1].splitlines() if l.startswith('\t')][1:]
 ar=np.frombuffer(b,offset=off,dtype=[('t','<f8'),('v','<f4',(len(names),))])
 for r,a in zip(s,np.split(ar,np.where(np.diff(np.abs(ar['t']))<0)[0]+1),strict=True):
  t=np.abs(a['t'])*1e6
  assert t[-1]>=26999
  x=dict(zip(names,a['v'].T))
  def first(q):
   z=t[q]
   return round(float(z[0]),5) if z.size else None
  ok=(t>10000)&(t<13999)
  risk=(t>=14000)&(t<16000)
  r['busmin']=min(x['bus'][risk])
  r['trip_us']=first(risk&(x['bus']<3.15))
  r['esp_us']=first(risk&(x['bus']<3))
  for pin,lo,hi in [('io',2.70,3),('ana',2.6,3),('core',1.425,1.575)]:
   v=x[pin]
   r['up_'+pin]=first(v>=lo)
   r['min_'+pin]=min(v[ok]);r['max_'+pin]=max(v[ok])
   r['loss_'+pin]=first(risk&((v<lo)|(v>hi)))
   r['end_'+pin]=first((t>17000)&(v<.1))
   r['maxrev_'+pin]=max(v[risk]-x['bus'][risk])
   assert abs(min(v[ok])-r[dict(io='lowio',ana='lowa',core='lowd')[pin]])<.001
  lose=[r[k] for k in ('esp_us','loss_io','loss_ana','loss_core') if r[k]!=None]
  r['marge_us']=min(lose)-r['trip_us'] if lose and r['trip_us'] else ''
  r['tstep_us']=max(np.diff(t[risk&(t<14002)]))
  r['reste']=max(r[k] for k in ['offd','offa','offio'])
  r['retour']=int(r['recover']>1.425 and r['loss_core']!=None)
 save(name,s)
 for k in ('min_io','min_ana','min_core','max_core','up_core','current','reste'):
  print(k,min(r[k] for r in s),max(r[k] for r in s))
 for j in range(6):
  g=[r for r in s if int(r['test'])==j]
  print(j,'bus',min(r['busmin'] for r in g),'marge µs',[round(r['marge_us'],3) if r['marge_us']!='' else '-' for r in g],'rétablissement',sum(r['retour'] for r in g),'maxrev',max(r['maxrev_io'] for r in g))
rows=lire('secoursH15',24)
assert 'Total elapsed time' in Path('secoursH15.log').read_text()
for r in rows:
 assert 1.425<r['init']<1.575
 r['avant']=int(r['valid']>=1.425 and r['validio']>=2.7 and r['valida']>=2.6)
 r['inverse']=max(r[k] for k in ('inv','inva','invd'))
 r['arret']=int(max(r[k] for k in ('offd','offa','offio','newio','newa','newd'))<.1)
 r['filtre']=int(r['avant'] and r['arret'] and r['inverse']<.3)
 print(r['protected'],r['delay_us'],r['reservoir'],r['avant'],round(r['inverse'],4),r['arret'],r['filtre'])
save('secoursH15',rows)
