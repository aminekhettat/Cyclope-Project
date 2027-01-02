"""Comparer les douze mesures natives au dépouillement indépendant."""
import csv,hashlib
from pathlib import Path
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
archive,=read('Archive.csv')
assert archive['SHA256_CIR']==hashlib.sha256(Path('Direct.cir').read_bytes()).hexdigest()
qual,=[r for r in read('../248-commutation/Qualification.csv') if r['Cas']=='Direct']
assert qual['Mesures']=='12' and not qual['Echecs']
rows=[]
for r in read('Direct-brut.csv'):
 k=r['Mesure']
 assert r['SHA256_RAW']==archive['SHA256_RAW']
 a=float(qual[k]);b=float(r['Valeur'])
 rows.append([k,r['Unite'],a,b,b-a])
assert len(set(s[0] for s in rows))==len(rows)==12
with open('Ecarts.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['Mesure','Unite','Journal','Relecture','Ecart'])
 w.writerows(rows)
for k,u,a,b,d in rows:
 print(k,d)
 assert abs(d)<{'s':1e-9,'V':1e-5,'A':1e-5,'W':1e-4}[u]
