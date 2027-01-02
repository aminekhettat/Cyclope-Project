from pathlib import Path
import csv,hashlib,re
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
for target in re.findall(r'\]\(([^)]+)\)',Path('README.md').read_text()):
 assert Path(target).is_file(),target
for n,size in dict(Matrices=408,Registre=269,Marges=2040,Cas=24,Reseaux=648,AvantApres=54,Capture=96,Rapports=34).items():
 assert len(read(n))==size,n
for r in read('Matrices'):
 assert hashlib.sha256(Path(r['Source']).read_bytes()).hexdigest()==r['SHA256']
for r in read('Rapports'):
 assert hashlib.sha256(Path(r['Rapport']).read_bytes()).hexdigest()==r['SHA256_rapport']
for r in read('Cas'):
 assert r['Phases_hors_limite']=='40'
print('Liens, volumes, rapports et matrices vérifiés')
