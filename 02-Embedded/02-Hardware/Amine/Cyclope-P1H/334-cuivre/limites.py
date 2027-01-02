"""Contrôles communs de courant, tubes et convergences."""
from charges import *
import numpy as np
from collections import Counter
proof=[];bench=[];via=[];converg=[];commands=[]
for fab in ('J','P'):
 verdict=read('Verdict-'+fab)
 assert len(verdict)==27
 assert len(read('Courants-'+fab))==1000 and len(read('Marges-'+fab))==85
 assert len(read('Detail-'+fab))==2635
 assert len(read('Retour-'+fab))==955
 assert all(float(r['Total_mW'])>=0 for r in read('Bilans-'+fab))
 for n in steps:
  path=source(fab,n)
  z=read(path+'-Z')
  a=read(path+'-Feuilles')
  tubes=read(path+'-Tubes') if Path(path+'-Tubes.csv').exists() else []
  files=sorted(Path('.').glob(fab+'-'+n+'-*-Z.csv'))
  assert len(files)==(2 if n in ('BAT','VSYS','AL1','V33','DOVDD','GND') else 1)
  for r in z:
   p=r['Port']
   power=sum(float(i['P_mW_par_A2']) for i in a if i['Port']==p)
   tube=sum(float(i['R_mOhm'])*float(i['I_par_A'])**2 for i in tubes if i['Port']==p)
   assert abs(power+tube-float(r[p]))<1e-5 and float(r['Residuel_A'])<1e-7
   proof.append([fab,n,p,r['Residuel_A'],power,tube,float(r[p]),power+tube-float(r[p])])
   if len(files)==2:
    other=next(f for f in files if f.name!=path+'-Z.csv')
    compare=next(t for t in read(other.with_suffix('')) if t['Port']==p)
    delta=100*(float(compare[p])/float(r[p])-1)
    converg.append([fab,n,p,r[p],compare[p],delta])
  if tubes:
   data=[r for r in read('Vias-'+fab) if r['Net']==n]
   for tag,group in [('service',[r for r in data if r['Profil'] in ('Capture_TX','Charge_active','Charge_seule') and r['Coin'] in ('Chaud','Bas')]),('contrainte',data)]:
    w=max(group,key=lambda i:float(i['RMS_max_A']))
    via.append([fab,n,tag,w['Profil'],w['Coin'],w['USB_A'],w['X_RMS'],w['Y_RMS'],w['Etage'],w['RMS_max_A'],max(float(i['Pic_max_A']) for i in group),w['Section_RMS_mil2'],w['Ensemble_mW']])
 # Limite conditionnelle de charge sous hypothèse d'un courant de port autorisé.
 limit=min(float(r['I10_A']) for r in verdict if r['Net'] in ('USB5','VBUS') or (r['Net'],r['Port'])==('GND','prise'))
 for profile in ('Charge_seule','Charge_active'):
  for port in (.5,1.):
   def evaluate(command):
    values=[]
    for phase in profiles[profile]:
     currents,_,margins,fail=solve(fab,70,3.7,.14,profile,(*phase[:-1],command),port)
     values.append((phase[0],currents['USB5']['prise'],currents['BAT']['pack'],fail))
    return moment([(d,i) for d,i,_,_ in values])[1],-sum(d*i for d,_,i,_ in values)/200,','.join(sorted(set(x for *_,x in values if x))) or 'OK'
   l,h=0,.32
   assert evaluate(l)[0]<limit<evaluate(h)[0]
   for j in range(25):
    mid=(l+h)/2
    if evaluate(mid)[0]<=limit:l=mid
    else:h=mid
   commands.append([fab,profile,port,limit,l,*evaluate(l),evaluate(.32)[0]])
 for r in read('../156-distribution/Conversion'):
  if r['Revision']!='156':continue
  for n,p,avg,rms,pk in [('LX1','bobine1','imoyl','ieffl','bobine'),('LX2','bobine2','imoyl','ieffl','bobine'),('BAT','pack','moybat','effbat','picbat'),('VSYS','buck','moysys','effsys','picsys')]:
   R=matrix(fab,n)[p][p]*1196.5
   bench.append([fab,n,p,r['Profil'],r[avg],r[rms],r[pk],R,R*float(r[pk]),R*float(r[rms])**2])
 print(fab,Counter(r['Verdict'] for r in verdict))
write('Controle','Fab Net Port Residu_A Feuilles_mW Tubes_mW Total_mW Ecart_mW',proof)
write('Convergence','Fab Net Port Fin_mOhm Grossier_mOhm Delta_pct',converg)
write('ViaCritique','Fab Net Mode Profil Coin Port_A X Y Etage Eff_A Pic_mode_A Section_mil2 Tubes_mW',via)
write('LimiteCharge','Fab Profil Port_A Filtre_A Consigne_A USB_eff_A Charge_moy_A Echecs USB_eff_initial_A',commands)
write('Plateaux','Fab Net Port Profil Moy_A Eff_A Pic_A R70_mOhm Chute_propre_mV P_propre_mW',bench)
print('Convergence',max(converg,key=lambda r:abs(r[-1])))
print('Charge',commands[:4])
