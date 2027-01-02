"""Courant admissible en émission seule, caméra encore partiellement alimentée."""
from pathlib import Path
import os,sys,csv,math
home=Path.cwd()
with open('../264-cadence/Separe.csv') as f:
 refs=[r for r in csv.DictReader(f,delimiter=';') if r['Bus']=='Repos' and r['SYS320_pendant_TX']=='1']
assert len(refs)==4
os.chdir('../232-courant')
sys.path.insert(0,str(Path.cwd()))
import charges as h
phase=h.profiles['Capture_TX'][2]
assert phase[1:]==(.355,0,.01,0,0,0,0)
rows=[];limits=[]
for ref in refs:
 fab=ref['Fab'];cell=int(ref['Cell_mOhm'])
 base=float(ref['TX_seul_V']);sim=float(ref['Simultane_V'])
 for path,loads in [('DVDD',(1,0,0)),('AVDD',(0,0,1)),('DOVDD',(0,1,0)),('Mixte',(.08,.0128,.035))]:
  def bound(ma,check=False):
   core,io,av=[ma*.001*x/sum(loads) for x in loads]
   p=(phase[0],.355,core,.01,io,0,av,0)
   k=1.1965
   def drop(net,port,**amps):
    z=h.matrix(fab,net)[port]
    return k*sum(z[q]*i for q,i in amps.items())
   rest=io+av+.000121
   def losses(i):
    g=dict(pack=i+rest,buck=i-.01,radio=.355,coeur=core,io=io,analogique=av,U95=.01/3,U96=.01/3,U97=.01/3)
    return ((cell*.001+.2)*(i+rest)+drop('BAT','pack',pack=i+rest)+drop('GND','pack',**g),
            drop('VSYS','buck',buck=i,LDO=io+av)+drop('GND','buck',**g))
   c,d=losses(0);r=losses(1)[1]-d
   u=3.2-d;power=3.3*(.36501+core)/.84
   i=2*power/(u+math.sqrt(u*u-4*r*power))
   voc=3.2+losses(i)[0]
   if check:
    currents,_,m,_=h.solve(fab,70,voc,cell/1000,'Capture_TX',p,0)
    assert abs(currents['BAT']['pack']-i-rest)<1e-8
    assert abs(m['BAT']-.2-.1*(i+rest))<1e-8
    assert min(m[n] for n in ('BAT','VIN','WROOM'))>0
   return voc,i+rest
  assert abs(bound(0)[0]-base)<1e-8
  for ma in [0,1,5,10,20,40,80,127.8,160]:
   v,ib=bound(ma,True)
   rows.append([fab,cell,path,ma,v,ib*1000,(sim-v)*1000])
  for rule,target in [('Gain_nul',sim),('Demi_gain',(base+sim)/2),('Voc345',3.45)]:
   if target<base:
    limits.append([fab,cell,path,rule,target,'impossible','',1000*(target-base)])
    continue
   lo,hi=0,300
   assert bound(hi)[0]>target
   for _ in range(45):
    mid=(lo+hi)/2
    if bound(mid)[0]<=target:lo=mid
    else:hi=mid
   v,ib=bound(lo,True)
   assert abs(v-target)<1e-10
   limits.append([fab,cell,path,rule,target,lo,ib*1000,1000*(target-base)])
os.chdir(home)
for name,header,data in [('Sensibilite','Fab Cell_mOhm Charge Residuel_mA Voc_min_V Pack_mA Gain_mV',rows),('Limites','Fab Cell_mOhm Charge Critere Voc_V Residuel_max_mA Pack_mA Budget_mV',limits)]:
 h.write(name,header,data)
print(len(rows),len(limits))
