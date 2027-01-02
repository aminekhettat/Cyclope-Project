"""Comparer les deux solveurs et contrôler les chutes statiques et les gardes."""
import csv,hashlib,re,sys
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
assert sys.argv[1:] in ([],["J"],["P"])
fabs=sys.argv[1:] or ["J","P"]
for fab in fabs:
 n='Capture'+fab
 text=Path(n+'.txt').read_text()
 assert text.splitlines()[0]==hashlib.sha256(Path(n+'.cir').read_bytes()).hexdigest()
 assert 'Total elapsed time:' in text
 minima={u:float(a) for u,a in re.findall(r'^io_(bas|u\d+): .*?=([0-9.]+)',text,re.M)}
 assert len(minima)==6
 ref={r["Point"]:float(r["Garde_uV"]) for r in read("Decouplage") if r["Fab"]==fab and r["Fraction"]=="1.0" and r["SHA256_cir"]==text.splitlines()[0]}
 assert len(ref)==11
 for label in minima:
  lt=(minima[label]-2.705)*1e6
  rc=ref[label]
  print(fab,label,lt,rc,lt-rc)
  assert abs(lt-rc)<5
  rows.append([fab,label,minima[label],lt,rc,lt-rc])
for row in read('Seuils'):
 assert float(row['Garde_bas_uV'])>=0>float(row['Garde_haut_uV'])
with open("Verification"+"".join(sys.argv[1:])+".csv",'w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Fab Point Minimum_V LT_uV RC_uV Ecart_uV'.split())
 w.writerows(rows)
