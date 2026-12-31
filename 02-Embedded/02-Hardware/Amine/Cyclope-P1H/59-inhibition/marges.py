import sys,csv
from pathlib import Path
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def get(name,n):
 s=Path(name+'.log').read_text().lower()
 assert 'total elapsed time' in s and not any(x in s for x in ('warning:', 'failed','error:'))
 return lire(name,n)
rails=get('coeurH59',8)
assert all(1.425<r['d0']<1.575 for r in rails)
rows=[]
for r in get('delaiH59',64):
 floating=int(r['fault'])//2
 if r['option']!='1':continue
 tc=min(x['td'] for x in rails if int(x['floating'])==floating)
 t=(tc-.012)*1e9
 timing=[(r[k]-1e-6)*1e9 for k in ('trst','tclk','tpwd')]
 rows.append([r['fault'],r['corner'],*[round(x,2) for x in (t,*timing,t-max(timing[:2]),t-max(timing))]])
assert len(rows)==32
with open('marges.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('defaut coin coeur_ns reset_ns horloge_ns pwdn_ns marge_RC_ns marge_totale_ns'.split())
 w.writerows(rows)
for m in (0,1,2,3):
 group=[r for r in rows if int(r[0])==m]
 print(m,min(group,key=lambda r:r[-1]),min(r[-2] for r in group))
cases=get('pwdH59',192)
out=[]
for cap in ['1e-10','1.5e-10']:
 for pull in [1010,1515,2222]:
  data=[x for x in cases if abs(float(x['cpwd'])-float(cap))<1e-15 and int(x['rp'])==pull]
  assert len(data)==32
  vals=[]
  for x in data:
   t=min(y['td'] for y in rails if int(y['floating'])==int(x['fault'])//2)-.012
   vals.append(1e9*(t-max(x['tpwd'],x['trst'],x['tclk'])+1e-6))
  out.append([cap,pull,sum(x>0 for x in vals),round(min(vals),2),round(max(x['p0'] for x in data),4),round(1e3*max(x['sink'] for x in data),4)])
with open('pwd.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('C_F R_ohm ordre_sur_32 marge_min_ns Vbas_max_V I_rappel_max_mA'.split())
 w.writerows(out)
