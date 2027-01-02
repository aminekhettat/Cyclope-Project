"""Bornes conditionnelles indépendantes de la macro TI, unités V, µs, µF et A."""
import csv,math
from pathlib import Path
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,h,tab):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(tab)
if __name__=='__main__':
 path=read('Conditions')[0]
 rs=float(path['Rs_ohm'])+.01+float(path['Ri_ohm'])+.03
 rows=[]
 for c in [.47,1]:
  for t in (2,20,200):
   # Sans charge, dérivée constante de V33. C155 et ESR en série.
   tau=rs*c
   ip=3.094*c/t*(-math.expm1(-t/tau))
   v=ip*(rs-.03)
   rows.append([c,t,tau,ip,v,ip*tau,3.094*c,3.094**2*c/2])
 save('Court','C155_uF Chute_us Tau_us Ipic_A VIN_fin_V Qapres_uC Qtotal_uC Energie_uJ',rows)
 tab=[]
 for k,co in [('H227/V1',1.1),('V2',2.)]:
  for cm in [0,1,2.2]:
   for rq in [120,240]:
    for cin in [.47,1]:
     for delay in [0,200]:
      for i in [0,100]:
       # 1.45 V est la borne d'emploi en entrée et non une garantie de décharge.
       floor=i*1e-6*rq
       t90=delay+rq*(co+cm)*math.log((1.575-floor)/(.09-floor))
       imax=cin*(2.6-1.45)/t90*1e6
       tab.append([k,co,cm,rq,cin,delay,i,t90,imax,(2.6-1.45)*cin*1000])
 save('Maintien','Carte Cpcb_uF Cmodule_uF QOD_ohm C155_uF Delai_us InjectionDV_uA T90_us CourantTotalMax_uA ChargeMax_nC',tab)
 print(len(rows),len(tab))
 for k in ('H227/V1','V2'):
  print(k,min(x[-2] for x in tab if x[0]==k and x[2]==1))
