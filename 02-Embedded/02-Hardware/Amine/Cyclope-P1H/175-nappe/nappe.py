"""Sensibilité au partage des retours sur le module, sous charges H174 figées."""
from pathlib import Path
import sys,os,math
from itertools import product
here=Path.cwd()
os.chdir('../174-horloge')
sys.path.insert(0,str(Path.cwd()))
from modele174 import *
g=matrix('GND',157,True)
grid=read('Grille.csv')
pins={int(r['Pad']):r for r in read('../154-chgled/connexions.csv') if r['Ref']=='J2' and r['Pad'].isdigit()}
table=[]
for r in read('../117-module/comparatif.csv'):
 m=int(r['module']);j=25-m
 assert j==int(r['pastille_si_centre'])
 p=pins[j]
 assert p['Fonction']==r['IADIY'].replace('-','_')
 table.append([m,r['IADIY'],j,p['Fonction'],p['Net']])
assert len(pins)==len(table)==24
os.chdir(here)
emit('Correspondance','Module Nom_IADIY J2 Fonction Net',table)
def diff(port):
 return k*(g[port]['io']-g[port]['analogique'])
rg=diff('io')-diff('analogique')
assert rg>0
def evaluer(r,ri,rd,ra,rb,rc,liaison):
 # Résistances réellement présentes à température de travail en ohms.
 # ri + rd = IO + DGND, ra + rb = AVDD + AGND, rc = DVDD.
 bus=r['Bus']
 io,dv,av=.0128,.080,.035
 a,b,pull,r95=courants(float(r['XCLK']),float(r['PCLK']),float(r['Activite']),float(r['Charge_pF']),bus)
 ack=pull['R25'] if bus=='ACK' else 0
 local=sum(pull.values())-ack
 esp=.355 if int(r['TX']) else .095
 gc={'pack':float(r['Ib_A']),'buck':float(r['Buck_A'])-sum(b.values())+local,
     'radio':esp+local,'io':io+ack,'coeur':dv,'analogique':av,
     **{u:a[u]+b.get(u,0) for u in logic},'R95':r95}
 gc['U161']-=r95
 ground=drop(g,gc,k)
 id0=io+dv+ack
 delta=ground['io']-ground['analogique']+rd*id0-rb*av
 shunt=delta/(rg+rd+rb+liaison)
 idg,iag=id0-shunt,av+shunt
 assert abs(idg+iag-id0-av)<1e-10
 gc['io']-=shunt;gc['analogique']+=shunt
 g2=drop(g,gc,k)
 vgap=g2['io']-g2['analogique']+rd*idg-rb*iag
 if math.isfinite(liaison):assert abs(vgap-liaison*shunt)<1e-11
 vio=float(r['IO0_V'])-io*ri-idg*rd+shunt*diff('io')
 vdv=float(r['DV0_V'])-dv*rc-idg*rd+shunt*diff('coeur')
 vav=float(r['AV0_V'])-av*ra-iag*rb+shunt*diff('analogique')
 return [vio,vdv,vav,1000*idg,1000*iag,1000*shunt,1000*vgap,1000*(vio-2.705)]
def conducteur(l,w,t):
 # l et w en mm, t en µm. Résistivité H156 à 70 °C.
 return .01724*k*l/(w*t)
def analyse():
 out=[];seuils=[]
 for r in grid:
  desc=[r[key] for key in ('XCLK','PCLK','Activite','Charge_pF','TX','Bus')]
  for resistance in (40,80):
   x=evaluer(r,*([resistance*kf/2000]*5),math.inf)
   assert abs(x[-1]-float(r['Marge'+str(resistance)+'_mV']))<1e-5
  for tie in (math.inf,.010,0.):
   for j in (0,.005,.010,.020,.050):
    for l,w,t in [(0,.3,35),(13,.3,35),(21,.3,35),(13,.3,18),(21,.2,18)]:
     cu=conducteur(l,w,t)
     x=evaluer(r,*([j+cu]*5),tie)
     out.append([*desc,tie*1000,j*1000,l,w,t,cu*1000,*x])
   lo,hi=0,.150
   assert evaluer(r,*([lo]*5),tie)[-1]>0 and evaluer(r,*([hi]*5),tie)[-1]<0
   for _ in range(24):
    mid=(hi+lo)/2
    if evaluer(r,*([mid]*5),tie)[-1]>=0:lo=mid
    else:hi=mid
   seuils.append([*desc,tie*1000,lo*1000,1000*(lo-conducteur(13,.3,35))])
 emit('Limites','XCLK PCLK Activite Charge_pF TX Bus Liaison_mOhm Rpar_branche_max_mOhm Contact_dispo_13mm_300um_35um_mOhm',seuils)
 emit('Retours','XCLK PCLK Activite Charge_pF TX Bus Liaison_mOhm Contact_mOhm L_mm W_mm T_um Cu_mOhm IO_V DV_V AV_V IDG_mA IAG_mA ID_vers_A_mA Delta_mV Marge_mV',out)
 print(len(out),len(seuils),rg)
 for t,b in product([math.inf,10.,0.],['Repos','Ecriture','ACK']):
  q=[v[-2] for v in seuils if v[-3]==t and v[5]==b]
  print(t,b,min(q),max(q))
if __name__=='__main__':analyse()
