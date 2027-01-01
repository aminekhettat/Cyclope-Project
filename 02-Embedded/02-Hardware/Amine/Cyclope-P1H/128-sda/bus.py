"""Contrôle du montage et des mesures LTspice du bus AXP, sans macromodèle."""
from pathlib import Path
import math,csv,re,itertools
def rows(p):
 return list(csv.reader(open(p),delimiter=';'))[1:]
pads={(r,p):n for r,p,_,_,n in rows('connexions.csv')}
bom={r:x for _,r,x,*_ in rows('BOM.csv')}
nets={n:int(count) for n,count,*_ in rows('Reseaux.csv')}
for n,r,i,j,tp in [('SDA','R12','39','24','TP18'),('SCK','R13','40','25','TP19')]:
 assert pads['U1',i]==pads['U4',j]==pads[tp,'1']==pads[r,'1']==n
 assert pads[r,'2']=='V33' and bom[r]=='2k2' and nets[n]==0
log=Path('busH128.log').read_text()
assert 'Total elapsed time:' in log and 'fail' not in log.lower()
steps=[tuple(map(float,r)) for r in re.findall(r'^\.step supply=(\S+) rp=(\S+) cb=(\S+)',log,re.M)]
assert len(steps)==30 and set(steps)==set(itertools.product([3,3.3,3.6],[2178,2222],[30e-12,100e-12,150e-12,160e-12,200e-12]))
data={}
for block in log.split('Measurement: ')[1:]:
 name=block.splitlines()[0]
 data[name]={int(i):float(x) for i,x in re.findall(r'^ +([0-9]+)\s+(\S+)',block,re.M)}
assert len(data)==6
with open('Bus.csv','w') as stream:
 w=csv.writer(stream,delimiter=';',lineterminator='\n')
 w.writerow(['V33_V','R_ohm','C_pF','Tr_ns','Tf_ns','Bas_V','Haut_V','Courant_mA','Marge_haut_S3_V','Marge_Tr_300ns','Marge_Tr_1000ns'])
 for i,(v,r,c) in enumerate(steps,1):
  tr,tf,lo,hi,ma,m=(data[k][i] for k in ['tr3070','tf7030','lowv','highv','sinkma','margin'])
  end=v-10e-6*r
  theory=r*c*math.log((end-.3*v)/(end-.7*v))
  assert abs(tr/theory-1)<.002 and abs(m-(hi-.75*v))<1e-5
  w.writerow([v,r,round(c*1e12),*(round(z,5) for z in [tr*1e9,tf*1e9,lo,hi,ma,m,300-tr*1e9,1000-tr*1e9])])
results=rows('Bus.csv')
assert sum(float(a[-2])>=0 for a in results)==20
assert sum(float(a[-1])>=0 for a in results)==30
assert sum(a[2]=='160' and float(a[-2])>=0 for a in results)==2
