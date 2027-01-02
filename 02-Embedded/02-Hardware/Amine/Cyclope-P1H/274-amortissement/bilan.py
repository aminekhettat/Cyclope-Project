"""Entrée du convertisseur. Même grille et mêmes fronts que H273."""
import modele as m
import numpy as np
rows=[];dem=[];cond=[]
for mesh in ('fin','large'):
 m.maille=mesh
 for k in ('H227','V1','V2'):
  a,b=m.parts(k,mesh)
  for tag,z in [('VSYS',a),('GND',b),('Boucle',a+b)]:
   cond.append([k,mesh,tag,np.linalg.eigvalsh(z).min()*1e3,*list(1000*z.diagonal())])
  for d in m.read('../273-fronts/Decalage.csv'):
   if d['Carte']!=k:continue
   cp=int(d['Cport_pF']);tr=float(d['Front_ns'])
   v=m.scan(k,cp,tr,.01)
   rows.append([k,mesh,cp,tr,float(d['Max_V']),*v,(float(d['Max_V'])-v[0])*1000])
  for d in m.read('../273-fronts/Demarrage.csv'):
   if d['Carte']!=k or float(d['Source_V'])!=4.4 or float(d['Descente_ns']) not in (5.,10.):continue
   cp=int(d['Cport_pF']);fall=float(d['Descente_ns'])
   v=m.pulse(k,4.4,cp,fall,.01)
   dem.append([k,mesh,cp,fall,float(d['Max_V']),*v,1000*(float(d['Max_V'])-v[2])])
m.save('Mailles','Carte Maille Net VPmin_mOhm Source_mOhm C7_mOhm C5_mOhm C6_mOhm',cond)
m.save('Decalage','Carte Maille Cport_pF Front_ns H273_V Max_V Ecart_max_ns T_max_ns Min_V Ecart_min_ns T_min_ns Gain_mV',rows)
m.save('Demarrage','Carte Maille Cport_pF Descente_ns H273_V Montee_ns Min_V Max_V Tpic_ns Gain_mV',dem)
for x,i in [(rows,5),(dem,7)]:
 for k in ('H227','V1','V2'):
  for t in sorted(set(r[3] for r in x)):
   y=[r for r in x if r[0]==k and r[1]=='fin' and r[3]==t]
   print(k,t,round(max(r[i] for r in y),5),round(min(r[-1] for r in y),3),sum(r[i]>6 for r in y))
