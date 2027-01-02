"""Tester une enveloppe de dates sans modifier la surveillance H172."""
from budget import *
from math import expm1
out=[]
a,z,d=167,175,50
assert 2*z<500<=3*a and z+d<=250 and a>d
budget=4000-(z-1)-3*z-d
for k,rail,R,c,b,i,t,limit,_,_,_,_ in tab:
 if limit!=2752:continue
 v=1575 if rail=='DV' else 2884
 tau=R*(c+b)
 f=i*.001*R
 band=tau*log((100-f)/(90-f)) if f<90 else float('inf')
 e=exp(-budget/tau)
 imax=(90-v*e)/(1-e)*1000/R
 iband=(90-10/expm1(a/tau))*1000/R
 ok=t<=budget and band<a
 assert ok==(i<=imax and i<iband)
 out.append([k,rail,R,c,b,i,t,band,budget,imax,iband,int(ok)])
 if b==1 and R>=240 and i in (0,100):print(k,rail,i,round(t,1),round(band,1),round(imax,2),round(iband,2),ok)
assert len(out)==240
write('Cadence','Carte Rail QOD_ohm PCB_uF Module_uF Retour_uA T90_us Bande_us Budget_us RetourTemps_uA RetourBande_uA Compatible',out)
