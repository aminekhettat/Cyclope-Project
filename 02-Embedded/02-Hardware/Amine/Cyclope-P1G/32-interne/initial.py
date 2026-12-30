"""Reprendre l'implantation du lot 30 et le plan BAT du lot 31."""
import pcbnew as k,sys,shapely as sh,numpy as np
from pathlib import Path
src=Path(sys.argv[1])/'Principal.kicad_pcb'
cfg=src.with_suffix('.kicad_pro');content=cfg.read_bytes()
if sys.argv[2]=="dense":
 import json
 p=json.loads(content);p["board"]["design_settings"]["rules"]["min_track_width"]=.1
 p["net_settings"]["classes"][0]["clearance"]=.1
 content=(json.dumps(p,indent=2)+"\n").encode()
b=k.LoadBoard(str(src))
ref=k.LoadBoard('../31-batterie/KiCad/Couloir/Principal.kicad_pcb')
b.SetCopperLayerCount(6)
for z in b.FindFootprintByReference('U4').Zones():z.SetLayerSet(k.LSET.AllCuMask(6))
for obj in list(ref.Zones())+list(ref.GetTracks()):
 if obj.GetNetname().endswith('/BAT') or (isinstance(obj,k.ZONE) and obj.GetLayer()!=k.In1_Cu and obj.GetNetname()=='GND'):
  t=obj.Duplicate();t.SetNet(b.FindNet(obj.GetNetname()));b.Add(t)
  if isinstance(obj,k.ZONE) and obj.GetLayer()==k.In3_Cu:
   c=obj.Outline().Outline(0)
   g=sh.Polygon([k.ToMM(c.CPoint(j)) for j in range(c.PointCount())]).buffer(.4)
   y,x=np.mgrid[0:420,0:850]
   for j,i in np.argwhere(sh.contains_xy(g,79+x*.05,63+y*.05)):print('I BAT',i,j)
for z in b.Zones():z.UnFill()
k.SaveBoard(str(src),b);cfg.write_bytes(content)
