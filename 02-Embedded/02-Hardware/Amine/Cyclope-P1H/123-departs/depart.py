"""Repartir de H122 G. Déplacer uniquement les composants listés."""
from pathlib import Path
import csv,pcbnew as k
src=Path('../122-couloirs')
file=Path('KiCad/Cyclope.kicad_pcb')
b=k.LoadBoard(str(src/file))
for o in list(b.GetTracks())+list(b.Zones()):
 b.Remove(o);o.thisown=False
moves={'U56':(51.375,1.025,0),'C56':(51.475,-1.15,180),'TP24':(51.55,-2.85,0),
 'R12':(51.55,-4.65,0),'R13':(53.7,-2.4,0),'C26':(46.135,5.765,0)}
rows=list(csv.reader(open(src/'Implantation.csv'),delimiter=';'))
for row in rows[1:]:
 r=row[0]
 if r not in moves:continue
 x,z,a=moves[r]
 f=b.FindFootprintByReference(r);assert f.GetLayer()==k.F_Cu
 f.SetPosition(k.VECTOR2I_MM(70+x,70-z));f.SetOrientationDegrees(a)
 q=f.GetBoundingBox(False,False)
 row[2:]=[x,z,a]+[round(v,5) for v in (q.GetLeft()/1e6-70,q.GetRight()/1e6-70,70-q.GetBottom()/1e6,70-q.GetTop()/1e6)]
with open('Implantation.csv','w') as stream:csv.writer(stream,delimiter=';',lineterminator='\n').writerows(rows)
k.SaveBoard(str(file),b)
