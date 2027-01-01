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
os.chdir('../174-horloge')
tx0=m.point(a,b,{'R39':pull['R39']},rr,False,1)
tx1=m.point(a,b,pull,rr,True,1)
os.chdir(root)
rows=[]
for fine in [True,False]:
 for bus,p,q in [('repos',repos,tx0),('ACK',actif,tx1)]:
  os.chdir(root.parent/"174-horloge")
  z=m.matrix('GND',157,fine)['io']
  os.chdir(root)
  amps={'pack':q[0]-p[0],'buck':q[1]-p[1],'radio':.260}
  terms=[-1e6*m.k*z[k]*i for k,i in amps.items()]
  total=sum(terms)
  if fine:assert abs(total-(q[6]-p[6])*1e6)<1e-5
  rows.append([.14 if fine else .20,bus,*amps.values(),*terms,total,(p[3]-q[3])*1000,(p[3]-q[3])*1e6/total])
  print(rows[-1])
m.emit('Contributions','Pas_mm Bus DeltaPack_A DeltaBuck_A DeltaRadio_A Pack_uV Buck_uV Radio_uV Gain_IO_uV Perte_SYS_mV Rejet_min_V_V',rows)
