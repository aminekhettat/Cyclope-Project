"""Comparer trois distributions de puissance à partir du même cuivre externe."""
import pcbnew as k,subprocess,shutil,csv,sys
from pathlib import Path
src=Path('../30-liaisons/KiCad/fin')
for name in sys.argv[1:] or ['Partage','Couloir','Plein']:
 D=Path('KiCad',name)
 shutil.copytree(src,D,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
 path=D/'Principal.kicad_pcb'
 b=k.LoadBoard(str(path))
 def net(t):return t.GetNetname().split('/')[-1]
 def xy(p):return tuple(round(x,4) for x in k.ToMM(p))
 bat=next(t.GetNet() for t in b.GetTracks() if net(t)=='BAT')
 for t in list(b.GetTracks()):
  if net(t)!='BAT':continue
  x,y=xy(t.GetStart());u,v=xy(t.GetEnd())
  if isinstance(t,k.PCB_VIA):
   if x==90.4:b.Delete(t)
  elif t.GetLayer()==k.B_Cu:
   if not (96.6<=min(x,u) and max(x,u)<=96.91):b.Delete(t)
  elif min(x,u)>86 and max(x,u)<110:b.Delete(t)
 def polygon(n,layer,points,priority=0):
  z=k.ZONE(b);z.SetLayer(layer);z.SetNet(n);z.SetAssignedPriority(priority)
  z.SetLocalClearance(220000);z.SetMinThickness(200000);z.SetPadConnection(k.ZONE_CONNECTION_FULL)
  z.SetIslandRemovalMode(k.ISLAND_REMOVAL_MODE_ALWAYS)
  chain=k.SHAPE_LINE_CHAIN()
  for x,y in points:chain.Append(k.VECTOR2I_MM(x,y))
  chain.SetClosed(True);z.AddPolygon(chain);b.Add(z)
 contour=[(79,63),(121,63),(121,81.72),(108,81.72),(107.72,82),(107,82),(107,83.5),(89,83.5),(89,82),(79,82)]
 couloir=[(84.9,73.2),(87.2,73.2),(89.1,74.55),(97.9,74.55),(106.1,66.35),(117.6,66.35),(117.6,69.15),(107.3,69.15),(99.1,77.35),(88.5,77.35),(84.9,75.2)]
 if name!='Partage':
  b.SetCopperLayerCount(6)
  for z in b.FindFootprintByReference("U4").Zones():z.SetLayerSet(k.LSET.AllCuMask(6))
  polygon(b.FindNet('GND'),k.In4_Cu,contour)
 polygon(bat,k.In2_Cu if name=='Partage' else k.In3_Cu,contour if name=='Plein' else couloir,1)
 b.BuildConnectivity();fill=k.ZONE_FILLER(b);fill.Fill(b.Zones());del fill
 k.SaveBoard(str(path),b);shutil.copy(src/'Principal.kicad_pro',D)
 subprocess.run(['kicad-cli','pcb','drc','--all-track-errors','--schematic-parity','-o',name+'-drc.rpt',str(path)],check=True)
 subprocess.run(['kicad-cli','sch','erc','--exit-code-violations','-o',name+'-erc.rpt',str(path.with_suffix('.kicad_sch'))],check=True)
