import csv,pcbnew as k
from pathlib import Path
src=Path('../124-commandes')
file=Path('KiCad/Cyclope.kicad_pcb')
b=k.LoadBoard(str(src/file))
moves={'D3':5,'D5':5,'R89':6,'C28':7}
rows=list(csv.reader(open(src/'Implantation.csv'),delimiter=';'))
for row in rows[1:]:
 r=row[0]
 if r not in moves:continue
 dz=moves[r]*.05
 f=b.FindFootprintByReference(r);p=f.GetPosition();p.y+=round(dz*1e6)
 if r=='D3':
  p.x-=100000
  for i in [2,5,6]:row[i]=round(float(row[i])-.10,5)
 if r=='C28':
  f.Flip(p,False);f.SetOrientationDegrees(0);p=k.VECTOR2I_MM(116.95,70.6);dz=0
  row[1:]=[1,46.95,-.6,0,46.015,47.885,-1.085,-.115]
 f.SetPosition(p)
 for i in [3,7,8]:row[i]=round(float(row[i])-dz,5)
with open('Implantation.csv','w') as stream:csv.writer(stream,delimiter=';',lineterminator='\n').writerows(rows)
k.SaveBoard(str(file),b)
