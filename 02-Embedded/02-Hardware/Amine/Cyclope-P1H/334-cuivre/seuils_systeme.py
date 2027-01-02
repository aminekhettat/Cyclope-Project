"""Recherche sur la tension à vide. Ne présume aucun seuil du PMIC."""
from charges import *
out=[]
for fab in ('J','P'):
 for cell in (.14,.4):
  for idx in (1,3):
   phase=profiles['Capture_TX'][idx]
   def at(voc):
    loads,d,m,f=solve(fab,70,voc,cell,'Capture_TX',phase,0)
    return loads,d,m
   a,b=3.32,4.2
   assert at(a)[2]['SYS']<0<at(b)[2]['SYS']
   for step in range(25):
    mid=(a+b)/2
    if at(mid)[2]['SYS']<0:a=mid
    else:b=mid
   loads,d,m=at(b)
   assert abs(m['SYS'])<1e-6 and 0<=b-a<1e-7
   low=at(3.32)[2]
   high=at(4.2)[2]
   assert high['IO']<0
   current=loads['AL1']['io']
   required=2.716-m['IO']
   budget=175+d['AL1','io']/current+1000*m['IO']/current
   other=sum(d[key] for key in [('DOVDD','io'),('GND','io')])+.023537*1000*(2*phase[4]+phase[2])
   assert abs((11-other)/current-budget)<1e-6
   out.append([fab,cell,phase[0],b,loads['BAT']['pack'],1000*low['SYS'],m['IO']*1000,high['IO']*1000,required,required/.97,3/1.03,budget])
write('Conditions','Fab Cellule_ohm Duree_ms Voc_SYS3200_V I_bat_A Marge_SYS3320_mV Marge_IO_mV Marge_IO4200_mV AL1_min_V Consigne_3pct_min_V Consigne_3pct_max_V Budget_AL1_U151_mOhm',out)
assert len(out)==8
