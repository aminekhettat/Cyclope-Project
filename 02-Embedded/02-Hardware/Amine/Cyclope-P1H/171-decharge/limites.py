"""Criblage RC seul avec fuite entrante constante, charge utile absente."""
from itertools import product
import math,csv
with open('Limites.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Rail QOD_ohm C_pcb_nF C_module_nF Injection_uA Plancher_mV Ctot_max_2ms_nF T90_us Marge_us'.split())
 for (rail,r,cap,v),facteur,ext,micro in product([('DV',120,1100,1.575),('AV',150,1100,2.884),('IO',150,1600,2.884)],(1,2),(0,470,1000,2200),(0,100,250,300,400)):
  r*=facteur
  final=micro*r*1e-6
  maxcap=t=margin=None
  if micro*r<90000:
   x=math.log((v-final)/(.09-final))
   maxcap=2e6/(r*x)
   t=(cap+ext)*r*x/1000
   margin=2000-t
   assert abs((v-final)*math.exp(-t*1000/(r*(cap+ext)))+final-.09)<1e-9
  w.writerow([rail,r,cap,ext,micro,final*1000,maxcap,t,margin])
