"""Comparer le seul complément H68 sur le contour corrigé. Les composants mobiles sont réservés par boîte."""
from verifier import *
import subprocess
def budget(board):
 verify(board)
 o.fixed.add('J3')
 for r in ['D6','D7','D8']:o.fixed.add(r)
 # Les fils restent visibles du côté arrière, déduire aussi leur projection.
 dims=read('../69-surface/empreintes.csv')
 compact=read('../69-surface/correspondance.csv')
 marks=read('../69-surface/largeurs.csv')
 assert len(dims)==len(compact)==153
 rows=[]
 for gap in (0,.10,.15,.20):
  free=[o.available(s,'Interfaces',gap).area for s in o.faces]
  for version,omit in [('H60',set('R681 R682 R683 R684 C681 U681 TP31'.split())),('H68',set())]:
   parts=sum(float(row[5]) for row in dims if row[0] not in o.fixed|omit)
   labels=sum(float(row[5]) for row in compact if row[0] not in omit)+sum(float(row[6]) for row in marks if row[1]=='Produit')
   rows.append([gap,version,*[round(x,3) for x in (*free,parts,labels,sum(free)-parts-labels)]])
 write('budget','Jeu_mm Version Avant_libre_mm2 Arrière_libre_mm2 Empreintes_mobiles_mm2 Textes_mm2 Solde_mm2',rows)
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as t:
  subprocess.run([sys.executable,'-B','projection.py',t],check=True)
  board=k.LoadBoard(str(Path(t)/'essai/P1A.kicad_pcb'))
  budget(board)
