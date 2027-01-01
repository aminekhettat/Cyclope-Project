"""Recherche sur la carte H164 sans modification des pistes ni de la commande."""
import sys,os
from pathlib import Path
sys.path.insert(0,str(Path('../184-fronts').resolve()))
import rc
root=Path.cwd()
os.chdir('../174-horloge')
sys.path.insert(0,str(Path.cwd()))
import modele174 as m
r=m.new['AL1','io']
a,b,pull,rr=m.courants(24,24,.5,30,'ACK')
repos=m.point(a,b,{'R39':pull['R39']},rr,False,0)
actif=m.point(a,b,pull,rr,True,0)
os.chdir(root)
import numpy as np
from scipy.signal import lfilter
import csv
mode="0"
os.chdir('../174-horloge')
tx0=m.point(a,b,{'R39':pull['R39']},rr,False,1)
tx1=m.point(a,b,pull,rr,True,1)
os.chdir(root)
def model(tx,on):
 for s in rc.lines:
  name=s[0]
  if name in ('Bbuck','Bpack'):
   j=int(name=='Bbuck')
   bas,haut=(tx0,tx1) if tx else (repos,actif)
   s[3]=f'I={bas[j]}+V(ctl)*({haut[j]-bas[j]})'
  elif name in ['I'+side+u for u in ('U95','U96','U97') for side in 'ab']:s[3]=str((a if name[1]=='a' else b)[name[2:]])
  elif name=='Iesp':s[3]='.355' if tx else '.095'
  elif name=='IaU161':s[4]=str((a['U161']-rr)*1000/24/3)
  elif name=='I95':s[4]=str(2*rr)
  elif name in ('Rflex','Rret'):s[3]=str(.020*m.kf)
 return rc.stamp(on,r*1.1965+.175,.5)
model(False,False)
source=rc.source.read_text().splitlines()
first=['H229 DOVDD 24MHz, pause TX durant SCCB',
 'Vtx tx 0 PWL(0 1 4.9u 1 5u 0 6.255u 0 6.355u 1 11.9u 1 12u 0 17.005u 0 17.105u 1 22.9u 1 23u 0)']
for s in rc.lines:
 name=s[0]
 if name=='Iesp':s=['Besp','gb','gr','I=.095+.260*V(tx)']
 if name in ('Bbuck','Bpack'):
  j=int(name=='Bbuck')
  s[3]+=f'+V(tx)*({tx0[j]-repos[j]})'
 if name=='I95':s[-2]='19.8333333333333n'
 if name in ('IaU161','I95'):s[-1]='41.66666666666667n)'
 if name.startswith('C') and s[3] in ('1u','100n'):s[3]={'1u':'500n','100n':'50n'}[s[3]]
 first.append(' '.join(s))
Path('Pause.cir').write_text('\n'.join(first+source[source.index(next(l for l in source if l.startswith('.model'))):])+'\n')
