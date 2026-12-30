from pathlib import Path
from courbes import lecture
import csv,math
def table(k):return list(csv.DictReader(open('rapports/'+k+'.csv'),delimiter=';'))
counts={r['banc']:int(r['cas']) for r in table('Controle')}
counts.update(Veille=6,Retour=6,Sonde=42,Reserve=16,Garde=12,Liaison=4)
for k,n in counts.items():
 rows=table(k)
 assert len(rows)==n and all(all(x!='' for x in r.values()) for r in rows),k
assert len(table('Disponibilite'))==24
for r in table('Veille'):
 assert abs(float(r['injection'])-float(r['residu'])/float(r['fuite']))<1e-8
for r in table('Sonde'):
 if float(r['deg'])==25:assert abs(float(r['vts'])-float(r['biais'])*1e4)<1e-6
for r in table('Reserve'):
 i=float(r['continu'])
 if float(r['entree'])>1.5:assert abs((float(r['fin'])-(.27552+.001)*i)*i-float(r['charge'])*4)<.001
p=Path('calculs/run-Hfv6z0/Liaison.raw')
h=p.open('rb').read(4096).split('Binary:\n'.encode('utf-16le'))[0].decode('utf16')
names=[s.split()[1].lower() for s in h.split('Variables:')[-1].splitlines() if s.strip()]
a,b,c=[names.index('v('+k+')') for k in ('out','g','sys')]
n=0
for row in lecture(p):
 t=abs(row[0])
 if t==0:lo=src=10;hi=-10
 if t>=.0064:
  x=row[a]-row[b]
  lo=min(lo,x);hi=max(hi,x);src=min(src,row[c])
 if abs(t-.0074)<1e-12:
  r=table('Liaison')[n]
  for k,y in [('creux',lo),('haut',hi),('source_min',src)]:assert abs(float(r[k])-y)<.005
  n+=1
assert n==4
print('Cas retenus hors témoins à découpage',sum(counts.values()))
print('Contrôles numériques réussis pour Veille, Sonde, Reserve et les quatre courbes Liaison.')
