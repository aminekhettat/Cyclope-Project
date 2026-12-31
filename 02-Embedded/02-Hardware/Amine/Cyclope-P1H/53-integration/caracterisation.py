"""Contrôle en lecture seule de la carte témoin ou d’une carte proposée."""
import pcbnew as k, csv, sys, re, collections
from pathlib import Path
src=Path(sys.argv[1]) if len(sys.argv)>1 else Path('../../Cyclope-P1E/Dossier/P1A.kicad_pcb')
board=k.LoadBoard(str(src))
silk={k.F_SilkS,k.B_SilkS}
def mm(a):return round(k.ToMM(a),5)
def write(name,rows):
 with open(name,'w') as f:csv.writer(f,delimiter=';',lineterminator='\n').writerows(rows)
print('KiCad',k.GetBuildVersion(),src.name,'cuivre',board.GetCopperLayerCount())
fp=sorted(board.GetFootprints(),key=lambda f:f.GetReference())
refs=[['Repère','Valeur','Couche','Visible','Hauteur_mm','Trait_mm','Même face','Précontrôle sérigraphie']]
tp=[['Repère','Nom déclaré','Réseau lu','Face','X_mm','Y_mm','Diamètre minimal_mm','Concordance']]
for f in fp:
 t=f.Reference()
 r=f.GetReference()
 side=t.GetLayer()==(k.B_SilkS if f.IsFlipped() else k.F_SilkS)
 ok=t.IsVisible() and side and t.GetTextHeight()>=k.FromMM(1) and t.GetTextThickness()>=k.FromMM(.15)
 refs.append([r,f.GetValue(),t.GetLayerName(),t.IsVisible(),mm(t.GetTextHeight()),mm(t.GetTextThickness()),side,'À inspecter' if ok else 'Écart'])
 if r.startswith('TP'):
  for p in f.Pads():
   n=p.GetNetname().lstrip('/')
   tp.append([r,f.GetValue(),n,f.GetLayerName(),mm(p.GetPosition().x),mm(p.GetPosition().y),mm(min(p.GetSize().x,p.GetSize().y)),n==f.GetValue()])
write('reperes.csv',refs)
write('pointes.csv',tp)
print('Repères',len(fp),'écarts',sum(a[-1]=='Écart' for a in refs[1:]),'TP',len(tp)-1,'noms différents',sum(not a[-1] for a in tp[1:]))
print('Couches',collections.Counter(a[2] for a in refs[1:]))
print('Textes libres sérigraphiés',[(i.GetText(),i.GetLayerName()) for i in board.GetDrawings() if i.GetLayer() in silk and hasattr(i,'GetText')])
print('Vias',sum(isinstance(i,k.PCB_VIA) for i in board.GetTracks()))
