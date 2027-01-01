"""Rejeu H229 avec les matrices multicouches à section réduite H232."""
import os,sys,csv
from pathlib import Path
import numpy as np
root=Path.cwd()
sys.path.insert(0,str(Path('../184-fronts').resolve()))
import rc
os.chdir('../174-horloge')
sys.path.insert(0,str(Path.cwd()))
import modele174 as m
from point import point
os.chdir(root)
a,b,pull,rr=m.courants(24,24,.5,30,'ACK')
def z(net,*args):
 files=sorted(Path('../232-courant').glob(f'{fab}-{net}-*-Z.csv'))
 tab=m.read(files[0])
 assert max(float(t['Residuel_A']) for t in tab)<1e-7
 return {i['Port']:{j['Port']:float(i[j['Port']])/1000 for j in tab} for i in tab}
def stamp(net,ports):
 d=m.matrix(net,157,True)
 M=m.k*np.array([[d[i][j] for j in ports] for i in ports])
 if net=='GND':
  t=np.eye(len(ports));t[0,0]=-1;t[2,1]=1
  M=t@M@t.T
 assert np.linalg.eigvalsh(M).min()>1e-8
 Y=np.linalg.inv((M+M.T)/2)
 assert np.max(abs(M@Y-np.eye(len(ports))))<1e-5
 n=0
 for s in rc.lines:
  if s[0][1:].startswith(net+'_'):
   ids=list(map(int,s[0].split('_')[1:]))
   s[-1]=str(1/Y[ids[0],ids[0]] if len(ids)==1 else Y[tuple(ids)])
   n+=1
 assert n==len(ports)**2
def configuration(fab,tx):
 if fab!='Ref':
  m.matrix=z
  for net,p in [('AL1','io'),('BAT','pack'),('AL2','analogique'),('AVDD','analogique'),('VIN_D','coeur'),('DVDD','coeur')]:
   m.new[net if net!='BAT' else 'BAT156',p]=z(net)[p][p]
 stamp('GND',['pack','buck','radio','analogique','io',*m.logic,'R95'])
 stamp('DOVDD',['io',*m.logic,'R24','R25','R39'])
 def state(ack):
  args=(a,b,pull if ack else {"R39":pull["R39"]},rr,ack,tx)
  if fab=="Ref":m.new["BAT156","pack"]=m.new.get(("BAT156","pack"),m.R.get(("BAT156","pack")))
  h=point(m,*args)
  if fab=="Ref":assert max(abs(i-j) for i,j in zip(h,m.point(*args)))<1e-8
  return h
 low,high=state(False),state(True)
 for s in rc.lines:
  name=s[0]
  if name in ('Bbuck','Bpack'):
   j=int(name=='Bbuck')
   s[3]=f'I={low[j]}+V(ctl)*({high[j]-low[j]})'
  elif name in ['I'+side+u for u in b for side in 'ab']:s[3]=str((a if name[1]=='a' else b)[name[2:]])
  elif name=='Iesp':s[3]='.355' if tx else '.095'
  elif name=='IaU161':s[4]=str((a['U161']-rr)*1000/24/3)
  elif name=='I95':s[4]=str(2*rr)
 return high
def simulation(sw,flex,div,total=None,complet=False,scale=.5):
 for s in rc.lines:
  if s[0] in ('Rflex','Rret'):s[3]=str(flex*m.kf*.001)
 r=m.new['AL1','io']*m.k
 rs=r+sw*.001 if total is None else total*.001
 assert rs>0
 v=rc.sim(rs,1/div,scale,1000/24)
 if complet:return v
 return [(v[4]-2.705)*1e6,(min(v[5:10])-2.705)*1e6,(v[10]-2.705)*1e6]
if __name__=="__main__":
 rows=[];loss=[]
 for fab in ('Ref','J','P'):
  for tx in (0,1):
   if fab=='Ref':os.chdir('../174-horloge')
   h=configuration(fab,tx)
   os.chdir(root)
   i=.0128+sum(a.values())+sum(pull.values())
   al=i*m.new['AL1','io']*m.k
   sw=i*.175
   dv=m.drop(m.matrix('DOVDD',157,True),dict(io=.0128,**a,**pull),m.k)['io'] if fab!='Ref' else 0
   if fab!='Ref':
    loss.append([fab,tx,h[3],h[5],(h[7]-2.705)*1000,i*1e3,al*1e3,sw*1e3,dv*1e3,(2.716-h[6]-al-sw-dv)*1e3,.0128*20*m.kf,(.0928+pull['R25'])*20*m.kf,(h[6]-2.705)*1e3-20*m.kf*(.1056+pull['R25'])])
   for rs,flex,div in [(175,20,12),(175,20,24)]+([] if fab=='Ref' else [(0,20,12),(175,.001,12),(0,.001,12)]):
    v=simulation(rs,flex,div)
    print(fab,tx,rs,flex,div,round(v[0],2),round(v[1],2),flush=True)
    if fab=='Ref':assert abs(v[0]-(-1056.6026 if tx else -1186.48246))<1
    rows.append([fab,tx,rs,flex,div,*v])
 m.emit('Essais','Fab TX U151_mOhm Branche_mOhm Div Garde_IO_uV Garde_logique_uV Moyenne_IO_uV',rows)
 m.emit('Chutes','Fab TX SYS_V Entree_ALDO_V Garde_logique_DC_mV I_AL1_mA AL1_mV U151_mV DOVDD_mV Masse_mV Flex_mV Retour_mV Garde_DC_mV',loss)
