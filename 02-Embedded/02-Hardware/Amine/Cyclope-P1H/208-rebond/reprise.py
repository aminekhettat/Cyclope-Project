"""Rebond statique SYS avec et sans changement d’activité caméra."""
import os,sys,math
from pathlib import Path
root=Path.cwd()
os.chdir('../174-horloge')
sys.path.insert(0,str(Path.cwd()))
import modele174 as m
grid=m.read('../206-batterie/Limites.csv')
def args(r):
 x,p,act,cl,tx,bus=list(r.values())[:6]
 return (*m.courants(float(x),float(p),float(act),float(cl),bus),bus=='ACK',int(tx))
def point(r,v):
 return m.point(*args(r),cell=int(r['Cell_mOhm'])/1000,voc=v)
def ligne(r):
 a,b=point(r,3.7),point(r,4.1)
 def coeff(x,y):
  dr=(x-y)/(a[1]-b[1])
  return x-dr*a[1],dr
 h,j=coeff(3.7-a[4],4.1-b[4])
 q,k=coeff(3.7-a[3],4.1-b[3])
 p=a[4]*a[1]
 def f(v):
  i=2*p/(v-h+math.sqrt((v-h)**2-4*j*p))
  return v-q-k*i
 for v in [3.7,4.1,float(r['Voc_SYS320_V'])]:
  assert abs(f(v)-(3.2 if v<3.7 else point(r,v)[3]))<1e-8
 return f
cases=[];tests=[];reprises=[];stats=[]
for c in [140,400]:
 g=[[r for r in grid if int(r['Cell_mOhm'])==c and int(r['TX'])==tx] for tx in [0,1]]
 f=[[ligne(r) for r in t] for t in g]
 for i,r in enumerate(g[0]):
  key=list(r.values())[:4]+[r['Bus']]
  assert key==list(g[1][i].values())[:4]+[g[1][i]['Bus']]
  cases.append([c,i,*key])
  for j,t in enumerate(g[1]):
   voc=float(t['Voc_SYS320_V'])
   before=f[0][i](voc)
   assert abs(f[1][j](voc)-3.2)<1e-8
   reprises.append([c,i,j,voc,before,(before-3.2)*1000])
   if i==j:assert abs(point(r,voc)[3]-before)<1e-8
 z=[x for x in reprises if x[0]==c]
 worst=max(z,key=lambda x:x[4])
 assert abs(point(g[0][worst[1]],worst[3])[3]-worst[4])<1e-8
 stats.append([c,min(x[5] for x in z),max(x[5] for x in z if x[1]==x[2]),*worst[1:]])
 # Test à source fixe juste sous la frontière TX. Le retour à 95 mA est immédiat dans le modèle.
 for v in (3.40,3.45,3.50,3.60,3.62):
  for i in range(72):
   pre,tx=[t[i](v) for t in f]
   tests.append([c,v,i,pre,tx,int(pre>=3.2 and tx<3.2),int(pre>=3.3 and tx<3.2),int(pre>=3.4 and tx<3.2)])
os.chdir(root)
assert len(reprises)==10368 and len(tests)==720
m.emit('Charges','Cell_mOhm Id XCLK PCLK Activite Charge_pF Bus',cases)
m.emit('Transitions','Cell_mOhm Avant Apres Voc_V SYS_avant_V Rebond_mV',reprises)
m.emit('Bilan','Cell_mOhm Min_mV Max_fixe_mV Avant Apres Voc_V SYS_avant_V Max_mV',stats)
m.emit('Rearmement','Cell_mOhm Voc_V Id SYS_repos_V SYS_TX_V Reprise320 Reprise330 Reprise340',tests)
print(stats)
for c in (140,400):
 for v in (3.4,3.45,3.5,3.6,3.62):
  z=[r for r in tests if r[:2]==[c,v]]
  print(c,v,[sum(r[i] for r in z) for i in (5,6,7)],min(r[3] for r in z),min(r[4] for r in z))
