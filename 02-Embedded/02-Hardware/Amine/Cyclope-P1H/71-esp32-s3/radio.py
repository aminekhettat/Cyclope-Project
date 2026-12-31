"""Contrôle du coefficient de réflexion de la ligne idéale et de la charge complexe."""
from pathlib import Path
import math,csv,re,itertools
log=Path('radioH71.log').read_text()
assert 'Total elapsed time' in log and not re.search(r'error:|failed|warning:',log,re.I)
steps=[dict((k,float(v)) for k,v in re.findall(r'(\w+)=(\S+)',s)) for s in log.splitlines() if s.startswith('.step')]
assert {(s['load'],s['react'],s['induct']) for s in steps}==set(itertools.product([25,50,75],[-25,0,25],[1e-10,6e-10,1.2e-9]))
def vals(title):
 block=log.split('Measurement: '+title)[1].split('Measurement:')[0]
 v=[float(s) for s in re.findall(r'\(([-.0-9e+]+)dB,',block)]
 assert len(v)==27
 return v
rows=[]
for s,peak,center in zip(steps,vals('gamma'),vals('center'),strict=True):
 z,x,l=[s[k] for k in ('load','react','induct')]
 def db(mhz):
  w=2*math.pi*mhz*1e6
  cap=1/(15.3938e9*25) if x<0 else 1e-6
  load=complex(z,w*(l+max(x,0)/15.3938e9)-1/(w*cap))
  return 20*math.log10(abs((load-50)/(load+50)))
 err=max(abs(db(2450)-center),abs(max(map(db,range(2402,2481)))-peak))
 assert err<.005,(s,err)
 rows.append([int(z),int(x),round(l*1e9,2),round(peak,4),round(center,4),round(err,6),peak<=-10])
with open('radio.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('R_ohm X_cible_ohm L_nH Max_dB Centre_dB Écart_dB Sous_moins_10_dB'.split());w.writerows(rows)
print('Cas',len(rows),'Sous le seuil',sum(row[-1] for row in rows),'Écart maximal dB',max(x[-2] for x in rows))
