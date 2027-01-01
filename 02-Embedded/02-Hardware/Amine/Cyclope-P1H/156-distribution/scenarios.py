"""Bilans de phase, courants conventionnels en A, durées en ms, résistances en ohms."""
import csv,math
from collections import defaultdict
def rows(file):
 with open(file) as f:return list(csv.DictReader(f,delimiter=';'))
data=rows('Convergence.csv')
R={(r['Reseau'],r['Trajet']):float(r['R20_mOhm'])/1000 for r in data}
def wire(n,t):return R[n,t]
def table(file,head,lines):
 with open(file+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(head.split())
  for line in lines:w.writerow([round(x,7) if isinstance(x,float) else x for x in line])
def moment(seq):
 total=sum(d for d,i in seq)
 return sum(d*i for d,i in seq)/total,math.sqrt(sum(d*i*i for d,i in seq)/total),max(abs(i) for _,i in seq)
# Durée, courant du module, courant coeur, charge V33 des traducteurs,
# charge DOVDD vers J2, autres charges DOVDD, analogique, charge batterie demandée.
idle=(140,.005,0,0,0,0,0,0)
cap=(40,.095,.08,.02,.0128,.018,.035,0)
tx=(19.9,.355,0,.01,0,0,0,0)
burst=(.1,.355,.10,.020,.060,.04,.040,0)
def charging(p):return (*p[:-1],.32)
profiles={'Capture_TX':[idle,cap,tx,burst],'Emission_soutenue':[(200,*burst[1:])],
 'Veille':[(200,.000013,0,0,0,0,0,0)],'Charge_seule':[(200,.000013,0,0,0,0,0,.32)],
 'Charge_active':list(map(charging,[idle,cap,tx,burst])),
 'Camera_haute':[(200,.355,.1,.03,.16,.04,.10,0)]}
def solve(rev,temp,scale,voc,cell,profile,phase,port):
 d,esp,core,video,io,aux,av,command=phase
 mult=(1+.00393*(temp-20))*scale
 def r(n,t):return mult*wire(n,t)
 rb=r('BAT156' if rev==156 else 'BAT','pack')+r('GND','pack')
 rpack=cell+.04+.02+.04
 rusb=.15+.05+.04+r('USB5','prise')+r('VBUS','entree')+r('GND','prise')
 load=esp+core+video+.000010
 sleep=profile in ('Veille','Charge_seule')
 P=3.3*load/(.65 if sleep else .84)
 # Hypothèses de courant hors conversion et de profil usine, y compris jauge et LED.
 rest=io+aux+av+.000011+.000100+.000010+(.0013 if command else 0)
 src=port>0
 charge=command
 ib=0;vs=3.7
 for step in range(150):
  a=r('VSYS','buck')+r('GND','buck')
  # Trajet partagé entre la sortie du PMIC et le point de distribution.
  vin=(vs+math.sqrt(max(0,vs*vs-4*a*P)))/2
  ireg=P/vin
  demand=ireg+rest
  limit=min(port,(5-4.36)/rusb) if src else 0
  charge=min(command,max(0,limit-demand))
  iu=min(limit,charge+demand)
  ib=demand-iu
  assert abs(iu+ib-demand)<1e-10
  vb= voc-ib*(rpack+rb)
  vu=5-iu*rusb if src else 0
  # Scénario conditionnel, pas de modèle de boucle du power path.
  target=min(4.4,vu-.15) if src and ib<=1e-9 else vb-ib*.10
  if abs(target-vs)<1e-9:break
  vs=(target+vs)/2
 else:raise ValueError((profile,phase))
 ia=io+aux+av
 valid=vs*vs>=4*a*P and vb>=3 and vin>=1.8 and (not src or vu>=4.36-1e-6) and (not ia or vs-ia*r('VSYS','LDO')>=3.016)
 currents={'BAT':ib,'USB5':iu,'VBUS':iu,'VSYS.buck':ireg,'VSYS.LDO':ia,'V33.radio':esp,'V33.video':video,'V33.coeur':core,'AL1':io+aux,'AL2':av,'AVDD':av,'DOVDD.io':io,'DOVDD.video':aux,'DVDD':core,'VIN_D':core,'LED':.0013 if command else 0,'GND.pack':ib,'GND.prise':iu,'GND.radio':esp,'GND.buck':ireg,'GND.io':io,'GND.coeur':core,'GND.analogique':av}
 return currents,[vb,vu,vs,vin,charge,valid]
if __name__=='__main__':
 details=[];stats=[];summary=[]
 for label,temp,scale,voc,cell in [('Froid',0,1,3.7,.14),('Nominal',20,1,3.7,.14),('Bas',70,1,3.32,.14),('Resistif',70,1.25,3.32,.40)]:
  for rev in (155,156):
   for profile,seq in profiles.items():
    ports=[.5,1.0] if profile.startswith('Charge') else [0]
    for port in ports:
     key=[rev,label,profile,port];by=defaultdict(list)
     for idx,phase in enumerate(seq):
      cur,res=solve(rev,temp,scale,voc,cell,profile,phase,port)
      details.append(key+[idx,phase[0],*res,*[cur[n] for n in ('BAT','USB5','VSYS.buck','VSYS.LDO')]])
      for n,i in cur.items():by[n].append((phase[0],i))
     for n,vals in by.items():
      avg,rms,peak=moment(vals)
      stats.append(key+[n,avg,rms,peak,sum(d for d,i in vals if abs(i)==peak),sum(d for d,i in vals)])
     summary.append(key+list(moment(by['BAT']))+list(moment(by['USB5'])))
 group='Revision Coin Profil Port_A '
 table('Phases',group+'Phase ms U1_BAT_V U1_VBUS_V U1_VSYS_V U3_VIN_V Charge_A Filtre_OK Ibat_A Iusb_A IversU3_A IversALDO_A',details)
 table('Courants',group+'Branche Moy_A Eff_A Pic_abs_A Duree_pic_ms Periode_ms',stats)
 table('Sources',group+'BAT_moy_A BAT_eff_A BAT_pic_A USB_moy_A USB_eff_A USB_pic_A',summary)
