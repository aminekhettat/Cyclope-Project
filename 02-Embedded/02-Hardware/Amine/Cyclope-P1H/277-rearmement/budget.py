"""Croisement du délai logiciel H172 et des 240 sensibilités H245."""
from math import exp,log,ceil,isfinite
import csv
def rows(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
def write(p,h,tab):
 with open(p+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(tab)
front=rows('Frontieres.csv')
def bound(p,d):return 4000-((p-1)+(499+p)+d)
assert len(front)==4
for r in front:
 t=bound(int(r['Pas_us']),int(r['Retard_us']))
 assert int(r['Seuil_us'])-t==int(r['Fin_us'])-4000==int(r['Decision']=='delai')
tab=[];maxi=[]
for r in rows('../245-cem/Sequence.csv'):
 k=r['Carte'];rail=r['Rail'];v=1575 if rail=='DV' else 2884
 R,c,b,i=[float(r[x]) for x in ('R_ohm','Cpcb_uF','Cmodule_uF','Retour_uA')]
 f=R*i/1000; tau=R*(c+b)
 t=tau*log((v-f)/(90-f)) if f<90 else float('inf')
 assert t==float(r['T90_us']) or abs(t-float(r['T90_us']))<1e-6
 for limit in [bound(250,250),bound(100,50),3500]:
  e=exp(-limit/tau)
  imax=(90-v*e)/(1-e)*1000/R
  bmax=limit/R/log((v-f)/(90-f))-c if f<90 else None
  ok=t<=limit
  assert (i<=imax)==ok
  tab.append([k,rail,R,c,b,i,t,limit,limit-ceil(t) if isfinite(t) else None,bmax,imax,int(ok)])
  if b==1 and i==0 and R>=240:
   maxi.append(tab[-1])
   if rail=='IO':print(k,limit,round(t,1),round(imax,2),round(bmax,4))
assert len(tab)==720 and len(maxi)==18
h='Carte Rail QOD_ohm PCB_uF Module_uF Retour_uA T90_us Budget_us Marge_us ModuleMax_uF RetourMax_uA Passe'
write('Budget',h,tab);write('Synthese',h,maxi)
