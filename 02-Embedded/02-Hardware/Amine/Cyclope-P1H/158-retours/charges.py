"""Chute différentielle aux bornes des récepteurs, tensions en V et courants en A."""
import csv,math
from pathlib import Path
from functools import lru_cache

def read(path):
 with open(path) as f:return list(csv.DictReader(f,delimiter=';'))
def emit(file,header,rows):
 with open(file+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(header.split())
  for r in rows:w.writerow([round(x,8) if isinstance(x,float) else x for x in r])
R={(r['Reseau'],r['Trajet']):float(r['R20_mOhm'])/1000 for r in read('../156-distribution/Convergence.csv')}
new={(r['Net'],r['Port']):float(r['R157_mOhm'])/1000 for r in read('../157-camera/Comparaison.csv')}
@lru_cache(None)
def matrix(net,rev,fine):
 num=157 if rev==157 and net=='DOVDD' else 156
 paths=sorted(Path('.').glob(f'{num}-{net}-*.csv'))
 assert len(paths)==2
 vals=read(paths[0 if fine else 1])
 keys=[r['Port'] for r in vals]
 return {r['Port']:{k:float(r[k])/1000 for k in keys} for r in vals}
def drop(Z,currents,k):
 return {i:k*sum(z[j]*a for j,a in currents.items()) for i,z in Z.items()}
def power(d,c):
 ans=sum(d[n]*i for n,i in c.items())
 assert ans>=-1e-10
 return ans*1000
logic=('U95','U96','U97','U109','U161')
def sim(rev,profile,tx,voc,cell,temp,flex,port,fine=True,split='base',rappels=None,ack=False,total=None,reseau=None):
 core,io,aux,av,video={'Fiche':(.064,.006,.018,.028,.02),'Capture':(.080,.0128,.018,.035,.02),
 'Pointe':(.1,.06,.04,.04,.02),'Haute':(.1,.16,.04,.1,.03)}[profile]
 if total is not None:aux=total
 rappels=rappels or {}
 tirage=sum(rappels.values())
 assert 0<=tirage<=aux
 distant=rappels.get('R25',0) if ack else 0
 local=tirage-distant
 esp=.355 if tx else .095
 k=1+.00393*(temp-20)
 a=lambda net:matrix(net,rev,fine)
 def r(net,t):
  return k*(new.get((net,t),R[net,t]) if rev==157 else R[net,t])
 io_aux={u:(aux-tirage)*(.3 if u in logic[:3] else .05) for u in logic}
 if split!='base':io_aux={u:(aux-tirage)*int(u==split) for u in logic}
 vid={u:video/3 for u in logic[:3]}
 c33={'radio':esp,'coeur':core,**vid}
 cio={'io':io,**io_aux,**rappels}
 assert abs(sum(cio.values())-io-aux)<1e-10
 v33=drop(a('V33'),c33,k)
 vio=drop(reseau or a('DOVDD'),cio,k)
 ext=cell+.04+.02+.04+r('BAT' if rev==155 else 'BAT156','pack')
 bus=.15+.05+.04+r('USB5','prise')+r('VBUS','entree')
 power33=3.3*(sum(c33.values())+.00001)/.84
 other=io+aux+av+.000121+(.0013 if port else 0)
 ib=iu=0.;buck=power33/3.3
 for _ in range(120):
  # Les trois traducteurs sont alimentés par U3 et U1. Leur retour V33
  # est Ux vers U1, puis U1 vers U3. Le sens du port buck est opposé.
  gc={'pack':ib,'prise':iu,'buck':buck-video+local,'radio':esp+local,'io':io+distant,'coeur':core,
      'analogique':av,**{u:io_aux[u]+vid.get(u,0) for u in logic}}
  g=drop(a('GND'),gc,k)
  assert abs(g['io']-g['coeur']-g['buck'])<1e-8
  sc={'buck':buck,'LDO':io+aux+av}
  sy=drop(a('VSYS'),sc,k)
  bat=voc-ib*ext-g['pack']
  usb=5-iu*bus-g['prise'] if port else 0
  sys=min(4.4,usb-.15) if port and ib<=1e-9 else bat-ib*.10
  vin=sys-sy['buck']-g['buck']
  assert vin>1.8
  nb=power33/vin
  demand=nb+other
  nu=min(port,demand+.32,max(0,(5-4.36-g['prise'])/bus))
  ni=demand-nu
  if max(abs(x-y) for x,y in [(ib,ni),(iu,nu),(buck,nb)])<1e-10:break
  ib,iu,buck=(ib+ni)/2,(iu+nu)/2,(buck+nb)/2
 else:raise ArithmeticError('absence de convergence')
 assert abs(iu+ib-buck-other)<1e-8
 inlet=sys-sy['LDO']
 aldo=min(2.716,inlet-.30)
 trunk=aldo-(io+aux)*(r('AL1','io')+.175)
 io_j=trunk-vio['io']-g['io']-flex*(io+(core+distant)/2)
 logic_min=min(trunk-vio[u]-g[u] for u in logic)
 av_j=aldo-av*(r('AL2','analogique')+.175+r('AVDD','analogique')+flex)-g['analogique']
 ldo_in=3.094-v33['coeur']-.45-core*r('VIN_D','coeur')-g['ldo']
 dv_j=min(1.47,ldo_in-.50)-core*r('DVDD','coeur')+g['ldo']-g['coeur']-flex*(core+(io+distant)/2)
 wroom=3.094-v33['radio']-g['radio']
 fmax=(trunk-vio['io']-g['io']-2.7)/(io+(core+distant)/2)
 dmax=(min(1.47,ldo_in-.50)-core*r('DVDD','coeur')+g['ldo']-g['coeur']-1.425)/(core+(io+distant)/2)
 return [ib,iu,bat,sys,vin,inlet,io_j,logic_min,av_j,ldo_in,dv_j,wroom,g['io']*1000,(g['coeur']-g['ldo'])*1000,
         power(g,gc),power(v33,c33),power(sy,sc),power(vio,cio),1000*min(fmax,dmax),
         int(sys>=3.2 and bat>=3 and inlet>=3.016 and io_j>=2.7 and logic_min>=2.7 and av_j>=2.6 and dv_j>=1.425 and wroom>=3)]
if __name__=='__main__':
 import itertools
 diag=[]
 for net,rev in [('GND',156),('VSYS',156),('V33',156),('DOVDD',156),('DOVDD',157)]:
  z=matrix(net,rev,True);p=matrix(net,rev,False)
  for key in z:
   expected=(new if rev==157 else R).get((net,key))
   x=z[key][key]
   assert abs(1-p[key][key]/x)<.02
   diag.append([rev,net,key,x*1000,100*abs(1-p[key][key]/x),max(abs(v-p[key][j]) for j,v in z[key].items())*1000,
                100*(x/expected-1) if expected else None])
 emit('Controle','Rev Net Port R_mOhm Variation_pct Max_coef_delta_mOhm Ecart_reference_pct',diag)
 samples=[]
 for rev,prof,tx,corner,f,port in itertools.product((155,156,157),('Fiche','Capture','Pointe','Haute'),(0,1),
  ('Normal','Bas','Resistif'),(.08,.25),(0,.5,1.)):
  temp=20 if corner=='Normal' else 70
  flex=f*(1+.00393*(temp-25))
  args=(rev,prof,tx,3.7 if corner=='Normal' else 3.32,.4 if corner=='Resistif' else .14,temp,flex,port)
  y=sim(*args);x=sim(*args,False)
  diff=max(abs(y[j]-x[j]) for j in range(2,12))*1000
  samples.append([rev,prof,tx,corner,f,port,*y,diff])
 emit('Marges','Rev Profil TX Coin FPC25_ohm Port_A BAT_A USB_A BAT_V SYS_V VIN_V ALDOIN_V IO_V Logique_min_V AV_V LDO_IN_V DV_V WROOM_V GND_IO_mV GND_DV_mV GND_mW V33_mW VSYS_mW DOVDD_mW FPC_max_temperature_mOhm Filtre Delta_maillage_mV',samples)
 print(len(samples),max(r[-1] for r in samples))
