"""Comparer les deux solveurs et contrôler les chutes statiques et les gardes."""
import csv,hashlib,re
from pathlib import Path
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
tests=read('Essais')
assert len(tests)==24
for s in read('Chutes'):
 assert abs(11-sum(float(s[k+'_mV']) for k in ('AL1','U151','DOVDD','Masse','Flex','Retour'))-float(s['Garde_DC_mV']))<1e-6
for s in tests:
 if s['Div']=='24':
  r,=[t for t in tests if t['Div']=='12' and all(t[k]==s[k] for k in ('Fab','TX','U151_mOhm','Branche_mOhm'))]
  for k in ('Garde_IO_uV','Garde_logique_uV'):assert abs(float(r[k])-float(s[k]))<1
rows=[]
for fab in ('J','P'):
 n='Capture'+fab
 text=Path(n+'.txt').read_text()
 assert text.splitlines()[0]==hashlib.sha256(Path(n+'.cir').read_bytes()).hexdigest()
 assert 'Total elapsed time:' in text
 minima={u:float(a) for u,a in re.findall(r'^io_(bas|u\d+): .*?=([0-9.]+)',text,re.M)}
 assert len(minima)==6
 t,=[r for r in tests if r['Fab']==fab and r['TX']=='0' and r['Div']=='24']
 for label,key in [('bas','IO'),(min((u for u in minima if u!='bas'),key=minima.get),'logique')]:
  lt=(minima[label]-2.705)*1e6
  rc=float(t['Garde_'+key+'_uV'])
  print(fab,label,lt,rc,lt-rc)
  assert abs(lt-rc)<5
  rows.append([fab,label,minima[label],lt,rc,lt-rc])
for row in read('Seuils'):
 assert float(row['Garde_bas_uV'])>=0>float(row['Garde_haut_uV'])
with open('Verification.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Fab Point Minimum_V LT_uV RC_uV Ecart_uV'.split())
 w.writerows(rows)
