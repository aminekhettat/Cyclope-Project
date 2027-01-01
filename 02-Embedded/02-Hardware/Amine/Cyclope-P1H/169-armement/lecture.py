"""Relever les fenêtres de sous-tension, tester la convergence des instants."""
from pathlib import Path
import math,csv,hashlib,re
def analyse(file):
 log=Path(file+'.txt').read_text()
 assert log.splitlines()[0]==hashlib.sha256(Path(file+'.cir').read_bytes()).hexdigest()
 assert 'Total elapsed time:' in log and not re.search('ERROR|FAIL|WARNING',log,re.I)
 x={m[1]:float(m[2]) for m in re.finditer(r'^(\w+): .*?=([-+.0-9eE]+) (?:at|FROM)',log,re.M)}
 x.update({m[1]:float(m[2])*1e6 for m in re.finditer(r'^(\w+): .*? AT ([-+.0-9eE]+)',log,re.M)})
 assert len(x)==19
 return x
coarse=analyse('Armement')
fine=analyse('Fin')
rows=[];phases=[]
for j,(n,seuil) in enumerate([('io',2.705),('av',2.605),('dv',1.430)]):
 for k,x in enumerate((coarse,fine)):
  a,b,start,end,c=[x[n+'_'+s] for s in ('avant','bas','chute','retour','apres')]
  assert a>seuil>b and c>seuil and 21121+1000*j<start<end<22000+1000*j
  rows.append([n,[1,.25][k],seuil,a,b,c,start,end,end-start])
 # Échantillons entiers strictement à l'intérieur de la première fenêtre.
 assert abs(rows[-1][6]-rows[-2][6])<1 and abs(rows[-1][7]-rows[-2][7])<1
 phases.append([j,math.floor(start)+1,math.ceil(end)])
with open('Fenetres.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Rail Pas_max_us Seuil_V Avant_V Minimum_V Apres_V Chute_us Retour_us Duree_us'.split());w.writerows(rows)
Path('Instants.txt').write_text(''.join(f'{i} {a} {b}\n' for i,a,b in phases))
for r in rows:print(r)
