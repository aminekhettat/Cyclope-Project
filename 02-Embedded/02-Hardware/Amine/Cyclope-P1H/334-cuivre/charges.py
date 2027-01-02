"""Bilans simultanés H333 sous contraintes de section. Courants en A, durées en ms."""
import csv,math,sys,os
from pathlib import Path
from collections import defaultdict
from functools import lru_cache
def read(n):
 with open(str(n)+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def write(n,h,rows):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split())
  for r in rows:
   assert len(r)==len(h.split()),(n,r)
   w.writerow([round(x,9) if isinstance(x,float) else x for x in r])
root=Path.cwd()
sys.path.insert(0,str(root.parent/'156-distribution'))
os.chdir('../156-distribution')
from scenarios import profiles,moment
os.chdir(root)
routes={(r['Net'],r['Port']):r for r in read('../223-led/Trajets')}
assert len(routes)==27
steps={n:r['Pas_mm'] for (n,p),r in routes.items()};steps['AL1']='0.02'
def source(fab,n):return f'{fab}-{n}-{steps[n]}'
@lru_cache(None)
def matrix(fab,n):
 rows=read(source(fab,n)+'-Z')
 return {v['Port']:{u['Port']:float(v[u['Port']])*.001 for u in rows} for v in rows}
def solve(fab,temp,voc,cell,profile,phase,port):
 d,esp,core,video,io,aux,av,command=phase
 k=1+.00393*(temp-20)
 led=.0013 if command else 0
 rest=io+aux+av+.000121+led
 power=3.3*(esp+core+video+.000010)/(.65 if profile in ('Veille','Charge_seule') else .84)
 # Vidéo V33 partagée entre les trois traducteurs, autres retours DOVDD
 # répartis entre les trois mêmes boîtiers. L'acquittement réel est traité en H229.
 logic={u:(aux+video)/3 if u in ('U95','U96','U97') else 0 for u in ('U95','U96','U97','U109','U161')}
 def drop(n,p):
  z=matrix(fab,n)[p]
  return k*sum(z[q]*i for q,i in currents[n].items())
 buck=power/3.3;iu=0
 for it in range(150):
  ib=buck+rest-iu
  currents={'BAT':dict(pack=ib),'USB5':dict(prise=iu),'VBUS':dict(entree=iu),'VSYS':dict(buck=buck,LDO=io+aux+av),
   'GND':dict(pack=ib,prise=iu,buck=buck-video,radio=esp,io=io,coeur=core,analogique=av,ldo=0.,**logic),
   'V33':dict(radio=esp,coeur=core,video=video),'DOVDD':dict(io=io,video=aux),
   'DVDD':dict(coeur=core),'VIN_D':dict(coeur=core),'AL1':dict(io=io+aux),'AL2':dict(analogique=av),
   'AVDD':dict(analogique=av),'VRTC':dict(led=led),'CHGLED':dict(led=led),'LED_A':dict(led=led)}
  vb=voc-ib*(cell+.1)-drop('BAT','pack')-drop('GND','pack')
  vu=5-iu*.24-drop('USB5','prise')-drop('VBUS','entree')-drop('GND','prise') if port else 0
  vs=min(4.4,vu-.15) if port and ib<=1e-8 else vb-ib*.1
  vin=vs-drop('VSYS','buck')-drop('GND','buck')
  assert vin>0
  wanted=power/vin
  nxt=min(port,wanted+rest+command)
  if max(abs(nxt-iu),abs(wanted-buck))<1e-10:break
  iu=(iu+nxt)/2;buck=(buck+wanted)/2
 else:raise ArithmeticError((profile,phase,port,voc))
 assert abs(ib+iu-buck-rest)<1e-8
 assert abs(drop('GND','coeur')+drop('GND','buck')-drop('GND','io'))<1e-6
 # Tests de tension, sans extrapoler la régulation aux points en défaut.
 inlet=vs-drop('VSYS','LDO')
 radio=3.094-drop('V33','radio')-drop('GND','radio')
 aldo=min(2.716,inlet-.30)
 vio=aldo-drop('AL1','io')-.175*(io+aux)-drop('DOVDD','io')-drop('GND','io')-.023537*(io*2+core)
 va=aldo-drop('AL2','analogique')-.175*av-drop('AVDD','analogique')-drop('GND','analogique')-.047074*av
 ld=3.094-drop('V33','coeur')-.45-drop('VIN_D','coeur')-drop('GND','ldo')
 vd=min(1.47,ld-.5)-drop('DVDD','coeur')+drop('GND','ldo')-drop('GND','coeur')-.023537*(core*2+io)
 margins={'BAT':vb-3,'VIN':vin-1.8,'WROOM':radio-3}
 if port:margins['USB']=vu-4.36
 if io+av+core:margins.update(SYS=vs-3.2,ALDO=inlet-3.016,IO=vio-2.705,AV=va-2.605,DV=vd-1.43)
 fail=','.join(n for n,v in margins.items() if v<0)
 return currents,{(n,p):1000*drop(n,p) for n in currents for p in currents[n]},margins,fail
def scenarios(fab):
 for corner,temp,voc,cell in [('Froid',0,3.7,.14),('Nominal',20,3.7,.14),('Chaud',70,3.7,.14),('Bas',70,3.32,.14),('Resistif',70,3.32,.4)]:
  for name,seq in profiles.items():
   for port in ([.5,1.] if name.startswith('Charge') else [0]):
    yield (fab,corner,temp,voc,cell,name,port),[(phase[0],*solve(fab,temp,voc,cell,name,phase,port)) for phase in seq]
if __name__=='__main__':
 fab=sys.argv[1]
 out=[];limits=[];power=[]
 for key,seq in scenarios(fab):
  for j,(d,c,v,m,f) in enumerate(seq):
   limits.append([*key,j,d,*[m.get(n) for n in 'BAT USB VIN SYS ALDO WROOM IO AV DV'.split()],f or 'OK'])
   for n in c:
    loss=sum(i*v[n,p] for p,i in c[n].items())
    assert loss>=-1e-9
    power.append([*key,j,d,n,loss])
  for n,p in routes:
   if n.startswith('LX'):continue
   amps=[(d,c[n][p]) for d,c,*_ in seq]
   avg,rms,pic=moment(amps)
   peak=sum(d for d,i in amps if abs(abs(i)-pic)<1e-8)
   mv=max(abs(v[n,p]) for _,_,v,_,_ in seq)
   selfR=1000*matrix(fab,n)[p][p]*(1+.00393*(key[2]-20))
   out.append([*key,n,p,avg,rms,pic,peak,sum(d for d,i in amps),selfR,mv,selfR*rms**2,int(all(not x[-1] for x in seq))])
 head='Fab Coin Cu_C Voc_V Cellule_ohm Profil USB_A '
 write('Courants-'+fab,head+'Net Port Moy_A Eff_A Pic_A Duree_pic_ms Cycle_ms R_mOhm Chute_simultanee_mV P_propre_mW Filtre_OK',out)
 write('Marges-'+fab,head+'Phase ms BAT_V USB_V VIN_V SYS_V ALDO_V WROOM_V IO_V AV_V DV_V Echecs',limits)
 write('Pertes-'+fab,head+'Phase ms Net P_totale_mW',power)
 print(len(out),len(limits),len(power))
