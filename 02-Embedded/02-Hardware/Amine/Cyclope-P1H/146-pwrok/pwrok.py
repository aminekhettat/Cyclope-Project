"""Contrôle du pont monté et comparaison LTspice au régime établi."""
from pathlib import Path
import csv,re
bom={r[1]:r[2] for r in list(csv.reader(open('BOM.csv'),delimiter=';'))[1:]}
assert [bom[i] for i in ('R89','R85','R56')]==['10 kΩ','280 kΩ','150 kΩ']
for name,dest in [('pwrokH146.log','PWROK.csv'),('flottantH146.log','Flottant.csv')]:
 log=Path(name).read_text()
 assert 'Total elapsed time:' in log and 'fail' not in log.lower()
 m={}
 for p in log.split('Measurement: ')[1:]:
  m[p.splitlines()[0].strip()]={int(i)-1:float(x) for i,x in re.findall(r'^ +([0-9]+)\s+(\S+)',p,re.M)}
 assert len(m)==6 and all(sorted(v)==list(range(16)) for v in m.values())
 with open(dest,'w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n')
  w.writerow(['Cas','Source_V','Rsource_ohm','C_pF','Coin','EN_V','Sense_V','Marge_EN_mV','Marge_Sense_mV','EN_bas_mV','Sense_bas_mV','Retard_Sense_ns','Erreur_DC_mV','EN_depuis_51us_us','Sense_depuis_51us_us'])
  for i in range(16):
   src=[1.8,3.3][i%2];rs=[100,100000][(i//2)%2];cp=[5,25][(i//4)%2];p=-1 if i<8 else 1
   en,s,lo,sl,tf,tr=[m[n][i] for n in ('enhi','sensehi','enlo','senselo','tfall','treset')]
   a=rs+10000*(1+.01*p);b=280000*(1+.01*p);c=150000*(1-.01*p)
   current=(src+25e-9*p*c)/(a+b+c)
   err=1000*max(abs(en-src+a*current),abs(s-src+(a+b)*current))
   assert err<1 and lo<.4 and sl<.3969 and en>1.2 and s>.405*1.02*1.03,(i,err)
   w.writerow([i,src,rs,cp,p,*[round(x,6) for x in (en,s,(en-1.2)*1000,(s-.405*1.02*1.03)*1000,lo*1000,sl*1000,(tr-tf)*1e9,err,tf*1e6-51,tr*1e6-51)]])
