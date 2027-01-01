"""Comparer les critères de criblage sans changer les règles de fabrication."""
import numpy as np,csv,os,sys,math
from pathlib import Path
base=Path.cwd()
os.chdir('../232-courant')
sys.path.insert(0,str(Path.cwd()))
from charges import *
out=[];tubes=[]
for fab in ('J','P'):
 verdict=read('Verdict-'+fab)
 t=read(f'{fab}-VBUS-0.04-Tubes')
 assert len(t)==9 and all(abs(abs(float(i['I_par_A']))-1)<1e-6 for i in t)
 u=read(base/f'{fab}-GND-0.14-Tubes')
 for label in ('J1.A1','J1.A12','prise'):
  q=[r for r in u if r['Port']==label and r['Etage']=='2']
  assert abs(sum(float(r['I_par_A']) for r in q)-1)<1e-6
  for r in q:
   if abs(float(r['I_par_A']))>.001:
    tubes.append([fab,label,r['Index'],r['X_mm'],r['Y_mm'],r['I_par_A']])
 for profile in ('Charge_active','Charge_seule'):
  for port in (.5,1.):
   for net in ('GND','VBUS','USB5'):
    limit=float(next(t for t in verdict if t['Net']==net and (net!='GND' or t['Port']=='prise'))['I10_A'])
    def test(value):
     agg=[]
     for phase in profiles[profile]:
      c,_,m,fail=solve(fab,70,3.7,.14,profile,(*phase[:-1],value),port)
      agg.append((phase[0],c['USB5']['prise']))
     return moment(agg)[1]
    lo=0;hi=.32
    assert test(lo)<limit<test(hi)
    for it in range(25):
     mid=.5*(lo+hi)
     if test(mid)<=limit:lo=mid
     else:hi=mid
    assert test(lo)<=limit<test(hi)
    out.append([fab,profile,port,net,limit,lo,hi,test(.32)-limit])
    if net=='GND':
     prev=next(r for r in read('LimiteCharge') if r['Fab']==fab and r['Profil']==profile and float(r['Port_A'])==port)
     assert abs(float(prev['Consigne_A'])-lo)<1e-7
os.chdir(base)
write('Seuils','Fab Profil Port_A Critere Filtre_A Bas_A Haut_A Depassement_initial_A',out)
write('VersDos','Fab Injection Index X Y A_par_A',tubes)
print([r for r in out if r[0]=='J' and r[2]==1])
print([r for r in tubes if r[0]=='J' and abs(float(r[-1]))>.05])
