"""Relever sans modification les positions physiques sur le témoin."""
import csv,pcbnew as k
b=k.LoadBoard('../../Cyclope-P1E/Dossier/P1A.kicad_pcb')
f=b.FindFootprintByReference('J2')
assert f.GetLayer()==k.B_Cu and f.GetOrientationDegrees()==90
with open('pastilles.csv','w') as stream:
 w=csv.writer(stream,delimiter=';',lineterminator='\n')
 w.writerow('numero net X Z largeur_Z'.split())
 for p in f.Pads():
  w.writerow([p.GetNumber(),p.GetNetname().split('/')[-1],round(p.GetPosition().x/1e6-70,4),round(70-p.GetPosition().y/1e6,4),p.GetBoundingBox().GetHeight()/1e6])
