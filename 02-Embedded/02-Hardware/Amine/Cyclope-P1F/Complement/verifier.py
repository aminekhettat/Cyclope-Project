from pathlib import Path
import csv,hashlib,zipfile
base=Path('Cyclope-P1F')
d=base/'Documents-R2'
s=base/'Complement'
for name,n in {'Camera':36,'Verrou':30,'USB':32,'Inhibition':20,'Vidange':12,'Charge':1,'Batterie':216,'Ponts':160,'Budget':504,'Bobine':48}.items():
 rows=list(csv.reader((s/(name+'.csv')).open(encoding='utf-8-sig'),delimiter=';'))
 assert len(rows)==n+1 and all(len(r)==len(rows[0]) for r in rows),name
for p in d.glob('*.csv'):
 rows=list(csv.reader(p.open(encoding='utf-8-sig'),delimiter=';'))[1:]
 assert len(set(r[0] for r in rows))==len(rows)
 if p.name.startswith('06'):
  t=(d/'02-Fonctions.md').read_text()
  for r in rows:assert r[5] in t and 'Risques '+r[3]+'.' in t,r[0]
 if p.name.startswith('05'):
  t=(d/'05-Composants.md').read_text()
  for r in rows:assert r[-1] in t,r[0]
 if p.name.startswith('03'):
  t=(d/'03-AMDEC.md').read_text()
  for r in rows:assert r[3] in t and r[18]=='Ouvert',r[0]
paths=list(d.glob('*'))
for line in (d/'Sources.sha256').read_text().splitlines():
 h,p=line.split('  ')
 p=Path(p)
 assert hashlib.sha256(p.read_bytes()).hexdigest()==h
 if p.parent==s:paths.append(p)
assert all(p.is_file() for p in paths)
z=base/'Cyclope-P1F-R2.zip'
with zipfile.ZipFile(z,'w',compression=zipfile.ZIP_DEFLATED) as a:
 for p in paths:a.write(p,p.relative_to(base))
with zipfile.ZipFile(z) as a:
 assert a.testzip() is None
 for p in paths:assert a.read(str(p.relative_to(base)))==p.read_bytes()
 print(len(paths),z,z.stat().st_size)
