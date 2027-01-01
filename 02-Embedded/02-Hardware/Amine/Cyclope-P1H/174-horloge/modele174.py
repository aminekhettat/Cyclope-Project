"""H164, alimentations différentielles. Courants DOVDD et V33 séparés par boîtier."""
import sys
from pathlib import Path
from functools import lru_cache
sys.path.insert(0,'../158-retours')
import charges as c
from charges import read,emit,logic,drop,new,R
@lru_cache(None)
def matrix(net,rev,fine):
 path,num={'GND':('.',174),'V33':('../164-diodes',164),'DOVDD':('../161-bord',161),'VSYS':('../158-retours',156)}[net]
 files=sorted(Path(path).glob(f'{num}-{net}-*.csv'))
 assert len(files)==2
 vals=read(files[0 if fine else 1])
 assert max(float(i.get('Residuel_A',0)) for i in vals)<1e-7
 return {i['Port']:{j['Port']:float(i[j['Port']])/1000 for j in vals} for i in vals}
c.matrix=matrix
new['AL1','io']=float(read('../161-bord/AL1-0.02.csv')[0]['R_mOhm'])/1000
k=1.1965
kf=1.17685
def courants(xclk,pclk,act,cl,bus,rapport=.5):
 # Fréquences de cycles en MHz et capacités en pF. Les courants sont en A.
 f=dict(U95=4*act*pclk,U96=4*act*pclk,U97=(1+2*act)*pclk)
 a={u:2*2.8*mhz*1e-6 for u,mhz in f.items()}
 b={u:(13+10)*3.3*mhz*1e-6 for u,mhz in f.items()}
 r95=2.8*rapport/990
 a.update(U109=0,U161=(16+cl)*2.8*xclk*1e-6+r95)
 pull={'R39':2.716/1485}
 if bus!='Repos':pull.update(R24=2.716/1485,R25=2.716/1485)
 return a,b,pull,r95
def point(a,b,pull,r95,ack,tx,fine=True,voc=3.7,cell=.14):
 # Capture H164, sans USB. U151 et U152 ouverts à la conduction.
 core,io,av=.080,.0128,.035
 aux=sum(a.values())+sum(pull.values())
 video=sum(b.values())
 esp=.355 if tx else .095
 distant=pull['R25'] if ack else 0
 local=sum(pull.values())-distant
 def r(net,t):return k*(new if (net,t) in new else R)[net,t]
 c33={'radio':esp,'coeur':core,**b}
 cio={'io':io,**a,**pull}
 v33=drop(matrix('V33',157,True),c33,k)
 vio=drop(matrix('DOVDD',157,True),cio,k)
 ext=cell+.04+.02+.04+r('BAT156','pack')
 power33=3.3*(sum(c33.values())+.00001)/.84
 other=io+aux+av+.000121
 ib=0.;buck=power33/3.3
 for _ in range(120):
  gc={'pack':ib,'buck':buck-video+local,'radio':esp+local,'io':io+distant,'coeur':core,
      'analogique':av,**{u:a[u]+b.get(u,0) for u in logic},'R95':r95}
  gc['U161']-=r95
  assert abs(sum(gc[u] for u in (*logic,'R95'))+local+distant-aux-video)<1e-12
  g=drop(matrix('GND',157,fine),gc,k)
  assert abs(g['io']-g['coeur']-g['buck'])<1e-8
  sy=drop(matrix('VSYS',157,True),{'buck':buck,'LDO':io+aux+av},k)
  bat=voc-ib*ext-g['pack']
  sys=bat-ib*.10
  vin=sys-sy['buck']-g['buck']
  nb=power33/vin
  ni=nb+other
  if max(abs(ib-ni),abs(buck-nb))<1e-10:break
  ib,buck=(ib+ni)/2,(buck+nb)/2
 else:raise ArithmeticError
 assert abs(ib-buck-other)<1e-8
 inlet=sys-sy['LDO']
 aldo=min(2.716,inlet-.30)
 trunk=aldo-(io+aux)*(r('AL1','io')+.175)
 io0=trunk-vio['io']-g['io']
 log=min(trunk-vio[u]-g[u] for u in logic)
 av0=aldo-av*(r('AL2','analogique')+.175+r('AVDD','analogique'))-g['analogique']
 ldo_in=3.094-v33['coeur']-.45-core*r('VIN_D','coeur')-g['ldo']
 dv0=min(1.47,ldo_in-.50)-core*r('DVDD','coeur')+g['ldo']-g['coeur']
 wroom=3.094-v33['radio']-g['radio']
 slopes=[kf*j for j in (io+(core+distant)/2,av,core+(io+distant)/2)]
 ceilings=[(v-th)/s for v,th,s in zip([io0,av0,dv0],[2.705,2.605,1.43],slopes)]
 assert min(sys-3.2,bat-3,inlet-3.016,wroom-3,log-2.705)>0
 assert ceilings.index(min(ceilings))==0
 return [ib,buck,bat,sys,vin,inlet,io0,log,av0,ldo_in,dv0,wroom,ceilings[0]*1000,slopes[0]]
