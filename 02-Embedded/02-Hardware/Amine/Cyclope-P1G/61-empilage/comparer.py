from champ import *
from itertools import product
rows=[]
for n,r in enumerate(csv.DictReader(open('fabricant.csv'),delimiter=';')):
 core=float(r['coeur_um']);prep=float(r['interieur_um']);ext=float(r['exterieur_um'])
 thick=(2*ext+2*prep+3*core+6*15.2+70)*.001
 assert abs(thick-float(r['fini_mm']))<.006
 for ref,g in product((4,5),(100,125)):
  z,dt,cap=ligne(core,prep,DK[r['type_interieur']],ref,g=g,h=2.5)
  rows.append(dict(cas=len(rows),code=r['code'],ref=ref,g_um=g,z=round(z,4),dt=round(dt,6),C=round(cap,3),ep=round(thick,5),haut=round(thick-(ext+core+30.4)*.001,5),bas=round((ext+core+30.4)*.001,5)))
def save(n,L):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,L[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(L)
save('modeles',rows)
def table(k):return 'table(cas,'+','.join(f"{r['cas']},{r[k]}" for r in rows)+')'
with open('lignes61.cir','w') as f:
 f.write('P1G F9 transmission, modes impairs equivalents\n.step param cas 0 19 1\n.step param sens list 0 1\n.step param front list 1n 4n\n.step param barrel list .15p 1p\n')
 for k in ('z','dt','ep','haut','bas','g_um'):f.write('.param '+k+'={'+table(k)+'}\n')
 f.write(open('ligne.inc.txt').read())
