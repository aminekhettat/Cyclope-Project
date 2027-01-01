"""Contrôler le câblage logique puis l'accord entre le modèle RC et LTspice."""
import csv,math,re
from pathlib import Path
pins={(r,p):n for r,p,_,_,n in list(csv.reader(open("connexions.csv"),delimiter=";"))[1:]}
for r,nets in [('U111',['V33','GND','GND','ARM_N','V33','ARM38']),('U110',['GND','GND','GPIO12','CLR2_N','V33','RUN'])]:
 assert [pins[r,str(k)] for k in range(1,7)]==nets
# Table 7-1 de TI par index binaire C,B,A.
def y(a,b,c):return [0,0,1,1,0,1,0,1][4*c+2*b+a]
for c in (0,1):
 assert y(0,1,c)==1-c
 for a in (0,1):assert y(a,0,c)==(a and c)
assert pins['U601','3']=='ARM_N' and pins['U601','13']=='CLR2_N'
s=Path('armnH147.log').read_text()
assert 'Total elapsed time:' in s and 'fail' not in s.lower()
assert list(map(int,re.findall(r'^\.step test=(\d+)',s,re.M)))==list(range(36))
m={}
for part in s.split('Measurement: ')[1:]:
 m[part.splitlines()[0].strip()]={int(i)-1:float(x) for i,x in re.findall(r'^ +([0-9]+)\s+(\S+)',part,re.M)}
with open('Horloge.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['Cas','Rsortie_ohm','Couplage_pF','Charge_pF','Front_ns','Pic_V','A_20ns_V','Erreur_max_mV'])
 for i in range(36):
  rd=[25,100,1e6][i//12];cm=[.1,.5,2][i%3];cl=[5,15][i//3%2];tf=[.5,3][i//6%2]
  tau=rd*(cm+cl)*.001
  peak=3.3*cm/(cm+cl)*tau/tf*(-math.expm1(-tf/tau))
  u,v=m['peak'][i],m['late'][i]
  err=1000*max(abs(u-peak),abs(v-peak*math.exp(-(18-tf)/tau)))
  assert err<.1,(i,err)
  w.writerow([i,rd,cm,cl,tf,round(u,6),round(v,6),round(err,6)])
