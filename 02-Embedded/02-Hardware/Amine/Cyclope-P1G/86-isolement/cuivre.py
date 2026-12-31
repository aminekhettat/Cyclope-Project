"""Verrou à effacement direct. Contour et positions des composants conservés."""
from pathlib import Path
import csv,random,sys
s=Path('../18-integration/router.py').read_text()
exec(s[:s.index('xy={')])
xy={x['ref']:(round(float(x['x'])-55,3),round(float(x['z'])+11.4,3)) for x in csv.DictReader(open('../24-detrompage/positions.csv'),delimiter=';')}
xy.update(J1=(1.8,10),U6=(26.2,3.4),C14=(30.8,2.4),R15=(30.8,3.8),J2=(18.15,1.85),J3=(20.4,1.85),
 R16=(24.5,6.1),R17=(24.5,7.5),R18=(24.5,8.9),R19=(24.5,10.3),R25=(24.5,11.7),
 U7=(10.5,17.4),C15=(15,17.6),R20=(15,18.75),J4=(5.6,11),J5=(5.6,13),
 R21=(8.0,7.4),R22=(8.0,9),R23=(8.0,10.6),R24=(8.0,12.2))
xy.update(D5=(20.55,17.8),Q1=(20.95,14.55),R27=(24.4,14.05),R28=(17.85,13.6),R29=(17.85,14.85))
xy.update(U8=(38.2,16.0),C16=(37.2,18.55),U9=(35.65,10.15),C17=(35.65,12.65),C18=(35.65,7.6),R26=(35.65,6.35),J6=(5.65,15.45))
exec(s[s.index("src=src[:src.index('xy={')"):s.index('exec(open')])
exec(Path('../18-integration/plans.py').read_text())
src=src.replace('KiCad/bom-Protege.csv','nomenclature.csv').replace("lib=='Boutons'","lib in ('Boutons','Cyclope')")

src=src.replace('board.Add(fp)',"if ref=='U9':fp.SetOrientationDegrees(90)\n board.Add(fp)")
src=src.replace("nets.xml","Protege.xml")
exec(src[:src.index('nx,ny=')])
def loc(x,y):return pos(x/20,y/20)
for line in Path('liaisons.txt').read_text().splitlines():
 typ,n,*nums=line.split()
 if typ=='V':
  v=k.PCB_VIA(board);v.SetPosition(loc(*map(int,nums)));v.SetWidth(mm(.5));v.SetDrill(mm(.3));v.SetLayerPair(k.F_Cu,k.B_Cu)
  v.SetNet(nets['/'+n]);board.Add(v)
 elif typ=='T':
  z,x,y,u,v,w=map(int,nums)
  assert z in (0,1) and w==160
  t=k.PCB_TRACK(board);t.SetLayer([k.F_Cu,k.B_Cu][z]);t.SetStart(loc(x,y));t.SetEnd(loc(u,v));t.SetWidth(mm(.16));t.SetNet(nets['/'+n]);board.Add(t)
 else:raise ValueError(line)
for x,y,s in [(18.15,3.18,'A'),(20.4,3.18,'G'),(4.1,11,'B'),(4.1,13,'G'),(39.55,18.5,'86'),(3.85,15.45,'W')]:
 t=k.PCB_TEXT(board);t.SetLayer(k.F_SilkS);t.SetText(s);t.SetPosition(pos(x,y));t.SetTextSize(k.VECTOR2I(mm(.8),mm(.8)));t.SetTextThickness(mm(.15));board.Add(t)
exec(src[src.index('for layer in (k.F_Cu'):])
