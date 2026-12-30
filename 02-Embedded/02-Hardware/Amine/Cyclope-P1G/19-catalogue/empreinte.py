import pcbnew as k, csv,sys
from pathlib import Path
sys.path.insert(0,'../05-verrou')
from resultats import lire
b=k.BOARD();f=k.FootprintLoad(str(Path('KiCad/Cyclope.pretty').resolve()),'DCT0008A')
f.SetPosition(k.VECTOR2I_MM(100,80));f.SetReference('U3');f.SetValue('TCA9406DCTR');f.SetFPID(k.LIB_ID('Cyclope','DCT0008A'));b.Add(f)
assert len(list(f.Pads()))==8
with open('plages.csv','w') as stream:
 w=csv.writer(stream,delimiter=';');w.writerow(['n','x','y','dx','dy','signal'])
 for pad in f.Pads():
  n=int(pad.GetNumber());p=pad.GetPosition();s=pad.GetSize()
  x,y=round(k.ToMM(p.x)-100,4),round(k.ToMM(p.y)-80,4)
  assert x==(-1.9 if n<=4 else 1.9) and y==round(-.975+.65*(n-1 if n<=4 else 8-n),4)
  assert (s.x,s.y)==(1100000,400000)
  w.writerow([n,x,y,1.1,.4,'SIOD GND VIO CSDA CSCL SCCB_EN V33 SIOC'.split()[n-1]])
for obj in [f.Reference(),f.Value()]:obj.SetVisible(False)
edge=k.PCB_SHAPE(b);edge.SetLayer(k.Edge_Cuts);edge.SetShape(k.SHAPE_T_RECT);edge.SetStart(k.VECTOR2I_MM(96,77));edge.SetEnd(k.VECTOR2I_MM(104,83));edge.SetWidth(50000);b.Add(edge)
k.SaveBoard('KiCad/Plages.kicad_pcb',b)
board=k.LoadBoard('KiCad/Plages.kicad_pcb')
f=board.GetFootprints()[0]
assert 19.2<f.GetCourtyard(0).Area()/1e12<19.4
print('Aire',f.GetCourtyard(0).Area()/1e12)
a=lire('sccb19',90)
with open('sccb.csv','w') as file:
 w=csv.DictWriter(file,a[0],delimiter=';');w.writeheader();w.writerows(a)
for rp in sorted(set(r['rp'] for r in a)):
 v=[r for r in a if r['rp']==rp]
 print(rp,max(r['tr_a'] for r in v),max(r['tr_b'] for r in v),max(r['courant'] for r in v),sum(max(r['tr_a'],r['tr_b'])>300e-9 for r in v))
