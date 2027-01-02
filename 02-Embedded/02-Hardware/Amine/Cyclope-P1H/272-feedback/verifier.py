"""Vérification des 96 mesures du pont de retour."""
import csv,math,re,hashlib,sys
from pathlib import Path
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(r)
log=Path('Pont.txt').read_text()
assert log.splitlines()[0]==hashlib.sha256(Path('Pont.cir').read_bytes()).hexdigest()
raw=dict(re.findall(r'^(pont\d+x[01]): .*?=([0-9.]+)',log,re.M))
refs=read('Attendus')
assert 'Total elapsed time:' in log and len(refs)==len(raw)==96
delta=[[r['Mesure'],r['Calcul_V'],raw[r['Mesure']],1e6*(float(raw[r['Mesure']])-float(r['Calcul_V']))] for r in refs]
err=max(abs(q[-1]) for q in delta)
print('Ecart maximal en µV',err)
assert err<.3
save('Verification','Mesure Calcul_V LTspice_V Delta_uV',delta)
