"""Contrôle du temps entre fronts et des limites aux bornes VIN-GND."""
import csv,hashlib,re
from pathlib import Path
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(r)
data=read('Impulsions')
assert len(data)==1890
assert all(float(r['Min_V'])<float(r['Source_V'])<float(r['Max_V']) for r in data)
out=[]
for k in ('H227','V1','V2'):
 for vs in (3.2,3.32,4.4):
  for tr in (.125,.5,1.,2.,5.,10.,20.):
   rows=[r for r in data if r['Carte']==k and float(r['Source_V'])==vs and float(r['Front_ns'])==tr]
   assert len(rows)==30
   pick=min(rows,key=lambda r:float(r['Garde_demarrage_V']))
   assert all(abs((float(r['Courant_limite_A'])>=float(r['Amplitude_A']))-(float(r['Garde_demarrage_V'])>=0))==0 for r in rows)
   out.append([k,vs,tr,min(float(r['Min_V']) for r in rows),max(float(r['Max_V']) for r in rows),min(float(r['Courant_limite_A']) for r in rows),sum(float(r['Garde_demarrage_V'])<0 for r in rows),sum(float(r['Garde_absolue_V'])<0 for r in rows),pick['Cport_pF'],pick['Ecart_fronts_ns'],max(float(r['Ecart_V']) for r in rows)])
save('Limites','Carte Source_V Front_ns Min_V Max_V Limite_A Hors_demarrage Hors_absolu Cport_critique_pF Intervalle_critique_ns Pas_V',out)
for v in [3.2,3.32,4.4]:
 for t in (2,5,10,20):
  print(v,t,*[(round(r[3],3),round(r[4],3),round(r[5],3),r[6],r[7]) for r in out if r[1:3]==[v,t]])
if not Path('Front.txt').exists():raise SystemExit('Journal en attente')
log=Path('Front.txt').read_text()
assert log.splitlines()[0]==hashlib.sha256(Path('Front.cir').read_bytes()).hexdigest()
raw=dict(re.findall(r'^(pic\d+(?:min|max)): .*?=([-+0-9.eE]+)',log,re.M))
assert len(raw)==24 and 'Total elapsed time:' in log
checks=[]
for r in read('Attendus'):
 for s in ('Min','Max'):
  k='pic'+r['Id']+s.lower()
  v=float(r[s+'_V']);d=float(raw[k])
  checks.append([k,v,d,1000*(d-v)])
save('Verification','Mesure Calcul_V LTspice_V Delta_mV',checks)
print('Delta max mV',max(abs(r[-1]) for r in checks))
