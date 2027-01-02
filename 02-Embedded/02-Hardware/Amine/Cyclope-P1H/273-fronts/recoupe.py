"""Contrôle du second lot, avec la même valeur explicite de résistance parallèle."""
from pathlib import Path
import csv,hashlib,re
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(r)
b=Path('BancR.cir').read_text()
assert b.count(' Rpar=1T')==48 and b.replace(' Rpar=1T','')==Path('Front.cir').read_text()
log=Path('BancR.txt').read_text()
assert log.splitlines()[0]==hashlib.sha256(b.encode()).hexdigest() and 'Total elapsed time:' in log
hits=dict(re.findall(r'^(pic\d+(?:min|max)): .*?=([-+.eE0-9]+)',log,re.M))
assert len(hits)==24
rows=[]
for r in read('Verification'):
 x=float(r['Calcul_V']);y=float(hits[r['Mesure']])
 rows.append([r['Mesure'],x,r['LTspice_V'],y,float(r['Delta_mV']),1000*(y-x)])
save('Amortissement','Id Calcul_V Implicite_V Explicite_V Implicite_mV Explicite_mV',rows)
for j in (-2,-1):
 print(max(abs(r[j]) for r in rows),sum(abs(r[j]) for r in rows)/24)
assert all(abs(float(r['Explicite_mV']))<.2 for r in read('Controle'))
assert len(read('Controle'))==9
