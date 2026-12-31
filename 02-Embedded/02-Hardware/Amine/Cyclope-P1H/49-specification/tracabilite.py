import csv,json
from pathlib import Path
def read(p):
 with open(p,encoding='utf-8-sig',newline='') as f:
  return list(csv.reader(f,delimiter=';'))
def write(p,rows):
 with open(p,'w',newline='') as f:
  csv.writer(f,delimiter=';',lineterminator='\n').writerows(rows)
fs,a,r=[read(p+'.csv') for p in ('fonctions','allocation','AMDEC')]
for x in (fs,a,r):
 assert all(len(i)==len(x[0]) for i in x)
assert [i[0] for i in fs[1:]]==[i[0] for i in a[1:]]==['F'+str(i) for i in range(1,19)]
g=Path('../../Cyclope-P1G/10-suivi/AMDEC.csv')
old=read(g)[1:]
assert len(set(i[0] for i in old))==len(old)==115
h=[['Source','Enregistrement','Données originales avec noms de champs','Disposition']]
for p in [g]+sorted(Path('..').glob('[0-4][0-9]-*/AMDEC.csv')):
 if p.parent.name.startswith('49-'):continue
 rows=read(p)
 for n,i in enumerate(rows[1:],2):
  if i:h.append([str(p),n,json.dumps([rows[0],i],ensure_ascii=False),'Historique à réexaminer sur monocarte'])
write('heritage.csv',h)
out=[fs[0]+a[0][1:]+['Risques H49','Risques P1G à revoir','Réception']]
for f,b in zip(fs[1:],a[1:]):
 ids=[i[0] for i in r[1:] if i[1]==f[0]]
 assert ids and f[4]=='V'+f[0][1:]
 out.append(f+b[1:]+[' '.join(ids),' '.join(i[0] for i in old if f[0] in i[1].split()),'À qualifier'])
assert set(i[0] for i in old)==set(' '.join(i[-2] for i in out[1:]).split())
write('cycleV.csv',out)
print(len(out)-1,len(r)-1,len(h)-1)
