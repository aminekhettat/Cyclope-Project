"""Sensibilités calculées sur les lignes de cuivre exportées et les longueurs KiCad."""
from collections import defaultdict
import csv,math
from pathlib import Path
def save(p,rows):
 with open(p,'w') as f:csv.writer(f,delimiter=';',lineterminator='\n').writerows(rows)
nets={n:(int(count),float(l),int(v)) for n,count,l,v in list(csv.reader(open('Reseaux.csv'),delimiter=';'))[1:]}
lengths=defaultdict(float)
for line in open('pistes.txt'):
 op,n,*args=line.split()
 if op!='T':continue
 h,x,y,u,v,w=map(float,args)
 lengths[n,h,w]+=math.hypot(u-x,v-y)*.05
for n,(_,l,_) in nets.items():
 assert abs(l-sum(d for (r,_,_),d in lengths.items() if r==n))<.001,n
sizes=[['Réseau','Largeurs_mm','Longueur_externe_mm','Longueur_interne_mm','Vias','T_C','Somme_R_mOhm','Chute_mV_0.5A','Chute_mV_1A','P_mW_1A']]
for n in ('BAT','VSYS','VBUS','USB5','LX1','LX2','DOVDD','AL1','AL2','AVDD','DVDD'):
 assert nets[n][0]==0
 w=sorted({w for r,h,w in lengths if r==n})
 a=sum(lengths[n,0,z]+lengths[n,1,z] for z in w);b=sum(lengths[n,2,z] for z in w);v=nets[n][2]
 for temp in (20,70):
  rho=1.724e-5*(1+.00393*(temp-20)) # ohm.mm
  # Scénario de sensibilité, cuivre externe 35 µm, interne 18 µm, paroi de via 20 µm
  R=rho*(sum(((lengths[n,0,z]+lengths[n,1,z])/.035+lengths[n,2,z]/.018)*1000/z for z in w)+v*1/(math.pi*.2*.020))*1000
  sizes.append([n," ".join(str(z/1000) for z in w),round(a,3),round(b,3),v,temp,round(R,2),round(.5*R,2),round(R,2),round(R,2)])
save('Puissance.csv',sizes)
dvp=[['Signal','Entrée_mm','Vias_entrée','Sortie_mm','Vias_sortie','Écart_entree_PCLK_mm','Écart_sortie_PCLK_mm','Écart_total_ps_scenario']]
def route(n):
 missing,l,v=nets[n];assert not missing,n
 return l+v # convention de longueur, 1 mm compté par changement de couche
for n in ['D'+str(i) for i in range(8)]+['HREF','VSYNC','PCLK']:
 i='A_'+n;a=route(i)-route('A_PCLK');b=route(n)-route('PCLK')
 dvp.append([n,*nets[i][1:],*nets[n][1:],round(a,3),round(b,3),round((a+b)*2/.299792458,1)])
save('Video.csv',dvp)
