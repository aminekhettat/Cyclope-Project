"""Relecture des lignes AMDEC avec conservation des décisions historiques."""
import csv,hashlib
from pathlib import Path
from collections import Counter
def read(p):
 with open(p) as f:return list(csv.reader(f,delimiter=';'))
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(r)
sources=[];notes={}
for file in sorted(Path('..').glob('???-*/AMDEC.csv')):
 num=int(file.parent.name.split('-')[0])
 if not 156<=num<=274:continue
 head,*rows=read(file)
 sources.append([num,file,len(rows),hashlib.sha256(file.read_bytes()).hexdigest()])
 for i,row in enumerate(rows,2):
  assert len(row)==len(head) and len(row)>=5,(file,row)
  key=(*row[:3],' / '.join(row[3:-1]),row[-1])
  notes.setdefault(key,[]).append(f'{file} L{i}')
old=read('../261-bilan/Registre.csv')[1:]
for r in old:
 assert set(r[-1].split(' | '))<=set(notes[tuple(r[:-1])])
print(len(old),len(sources),sum(s[2] for s in sources),len(notes),Counter(k[-1] for k in notes).most_common(10))
save('Registre','Fonction Mode Effet Mesures Etat Sources',[[*k,' | '.join(v)] for k,v in sorted(notes.items())])
save('Sources','Revision Fichier Lignes SHA256',sources)
