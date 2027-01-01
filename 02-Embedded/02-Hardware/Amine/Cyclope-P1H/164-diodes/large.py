"""Élargissement du cuivre au dos vers D2 après comparaison à H161."""
import sys
sys.path.insert(0,'../163-usb')
import essai as e
from region import *
e.dest=Path('Renfort')
source=Path('../163-usb/Direct')
def make():
 b=load(source)
 changed=[]
 for t in b.GetTracks():
  if isinstance(t,k.PCB_VIA) or t.GetLayer()!=k.B_Cu:continue
  points=tuple(map(xy,(t.GetStart(),t.GetEnd())))
  for net,width in [(52,.25),(87,.20)]:
   chain=e.paths[net]+([(115.25,73.30)] if net==87 else [])
   if points in list(zip(chain,chain[1:])):
    assert t.GetNetname()==('GND' if net==52 else 'USB_DM')
    changed.append([t.GetNetname(),*points[0],*points[1],t.GetWidth()/1e6,width])
    t.SetWidth(round(width*1e6))
 assert len(changed)==7,changed
 with open("Sections.csv","w") as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Net x1 y1 x2 y2 Avant Apres'.split());w.writerows(changed)
 b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
 shutil.copytree(source,e.dest,dirs_exist_ok=True);k.SaveBoard(str(e.dest/file),b)
if sys.argv[1]=='carte':make()
elif sys.argv[1]=='confirmer':
 a=load(source);b=load(e.dest)
 for net in cases:
  delta=sum(u.symmetric_difference(v).area for u,v in zip(copper(a,net)[0],copper(b,net)[0]))
  if net!='GND':assert delta<1e-8,(net,delta)
  elif delta>0:print('GND',delta)
else:e.check(sys.argv[1])
