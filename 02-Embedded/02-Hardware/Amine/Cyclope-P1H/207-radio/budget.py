"""Reconstruction par bilans au nœud SYS et superposition des courants de retour."""
import os,sys,math
from pathlib import Path
from scipy.optimize import brentq
root=Path.cwd()
os.chdir('../174-horloge')
sys.path.insert(0,str(Path.cwd()))
import modele174 as m
z=m.matrix('GND',157,True)
sy=m.matrix('VSYS',157,True)
def calcul(r):
 x,p,act,cl,_,bus=list(r.values())[:6]
 a,b,pull,rr=m.courants(float(x),float(p),float(act),float(cl),bus)
 aux=sum(a.values())+sum(pull.values())
 video=sum(b.values())
 io=.0128;core=.080;av=.035
 rest=io+aux+av+.000121
 local=sum(pull.values())-(pull['R25'] if bus=='ACK' else 0)
 def pertes(q,esp):
  gc={'pack':q+rest,'buck':q-video+local,'radio':esp+local,'io':io+sum(pull.values())-local,'coeur':core,
      'analogique':av,**{u:a[u]+b.get(u,0) for u in m.logic},'R95':rr}
  gc['U161']-=rr
  g=m.drop(z,gc,m.k)
  vs=m.drop(sy,{'buck':q,'LDO':io+aux+av},m.k)
  return vs['buck']+g['buck'],g['pack']
 d0,g0=pertes(0,0)
 dq,gq=pertes(1,0);de,ge=pertes(0,1)
 def source(esp,cell):
  u=3.2-d0-(de-d0)*esp
  power=3.3*(esp+core+video+.00001)/.84
  q=2*power/(u+math.sqrt(u*u-4*(dq-d0)*power))
  d,g=pertes(q,esp)
  assert abs(q*(3.2-d)-power)<1e-10
  assert abs(g-g0-(ge-g0)*esp-(gq-g0)*q)<1e-10
  return 3.2+g+(q+rest)*(cell+.20+m.k*m.R['BAT156','pack'])
 return source
rows=[];checks=[]
grid=m.read('../206-batterie/Limites.csv')
for j,r in enumerate(grid):
 if r['TX']=='1':continue
 t=grid[j+3]
 key=lambda s:[s[k] for k in ('XCLK','PCLK','Activite','Charge_pF','Bus','Cell_mOhm')]
 assert t['TX']=='1' and key(t)==key(r)
 source=calcul(r);cell=int(r['Cell_mOhm'])/1000
 for esp,row in [(.095,r),(.355,t)]:
  err=1e6*(source(esp,cell)-float(row['Voc_SYS320_V']))
  assert abs(err)<.02
  checks.append([*key(r),1000*esp,err])
 for v in (3.32,3.4,3.5,3.6,3.7):
  if source(0,cell)>v:limit=0;state='Impossible'
  elif source(.355,cell)<=v:limit=.355;state='TX'
  else:
   limit=brentq(lambda i:source(i,cell)-v,0,.355)
   assert abs(source(limit,cell)-v)<1e-10
   state='Repos insuffisant' if limit<.095 else 'Intermediaire'
  rows.append([*key(r),v,1000*limit,state])
os.chdir(root)
assert len(rows)==720 and len(checks)==288
head='XCLK PCLK Activite Charge_pF Bus Cell_mOhm '
m.emit('Budget',head+'Voc_V Budget_mA Etat',rows)
m.emit('Controle',head+'ESP_mA Ecart_uV',checks)
stats=[]
for c in ('140','400'):
 for v in (3.32,3.4,3.5,3.6,3.7):
  a=[r[7] for r in rows if r[5]==c and r[6]==v]
  assert len(a)==72
  stats.append([c,v,min(a),max(a),sum(i>=95 for i in a),sum(i>=355 for i in a)])
  print(stats[-1])
m.emit('Synthese','Cell_mOhm Voc_V Min_mA Max_mA N95 N355',stats)
