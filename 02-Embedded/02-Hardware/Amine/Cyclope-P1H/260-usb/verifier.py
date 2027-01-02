"""Contrôle du modèle fréquentiel par LTspice et invariants des trois cartes."""
import re,csv,hashlib
from pathlib import Path
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
log=Path('Paire.txt').read_text()
assert log.splitlines()[0]==hashlib.sha256(Path('Paire.cir').read_bytes()).hexdigest() and 'Total elapsed time:' in log
vals={(kind,i):float(v) for kind,i,v in re.findall(r'^(dif|somme)(\d+): .*?=\(([-.0-9]+)dB,.*? at 100000000$',log,re.M)}
assert len(vals)==16
for n,count in [('Trajets',4),('Retours',8),('Pads',12),('Derivations',4)]:
 def rows(card):return sorted(tuple(list(x.values())[1:]) for x in read(n) if x['Carte']==card)
 assert len(rows('H227'))==count and rows('H227')==rows('V1')==rows('V2')
for r in read('../245-cem/Retours'):
 if r['Net'] in ('USB_DP','USB_DM'):
  x=[a for a in read('Axes') if a['Carte']==r['Carte'] and a['Net']==r['Net']]
  assert abs(sum(float(y['L_mm']) for y in x)-float(r['Longueur_mm']))<1e-7
  assert sum(y['Couche']=='via' for y in x)==int(r['Vias'])
ac=read('Conversion')
assert len(ac)==192 and len(read('Insertion'))==96
out=[]
for case in read('Cas'):
 z,=[r for r in ac if r['Rcm_ohm']=='45' and r['MHz']=='100' and all(r[k]==case[k] for k in ('Profil','Sens','Etat'))]
 i=case['Index']
 d=vals['dif',i];s=vals['somme',i]
 dd=float(z['TX_DD_dB']);cd=float(z['TX_CD_rel_dB'])
 out.append([i,z['Profil'],z['Sens'],z['Etat'],d,s-d,dd,cd,max(abs(d-dd),abs(s-d-cd))])
assert len(out)==8 and max(r[-1] for r in out)<1e-6
with open('Verification.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Cas Profil Sens Etat LT_DD_dB LT_CD_rel_dB AC_DD_dB AC_CD_rel_dB Ecart_dB'.split());w.writerows(out)
print('Ecart dB',max(r[-1] for r in out))
