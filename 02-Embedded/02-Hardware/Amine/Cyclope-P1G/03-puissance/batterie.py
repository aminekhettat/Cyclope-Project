"""Étude d'un renforcement local de BAT. La priorité s'applique sur In2 uniquement."""
from pathlib import Path
import pcbnew as k,shutil,subprocess
from shapely import LineString,union_all
for taille in [.6,1.2]:
 dossier=Path('bat'+str(round(taille*10)))
 shutil.copytree('routage',dossier,dirs_exist_ok=True)
 cible=dossier/'P1A.kicad_pcb'
 b=k.LoadBoard(str(cible.resolve()))
 pistes=[LineString([(p.x/1e6,p.y/1e6) for p in (i.GetStart(),i.GetEnd())]) for i in b.GetTracks() if i.GetNetname()=='BAT' and not isinstance(i,k.PCB_VIA) and i.GetLayer()==k.In2_Cu]
 pol=union_all(pistes).buffer(taille,quad_segs=2).simplify(.04,preserve_topology=True)
 assert pol.geom_type=='Polygon' and not pol.interiors
 z=k.ZONE(b);z.SetLayer(k.In2_Cu);z.SetNet(b.FindNet('BAT'));z.SetAssignedPriority(1)
 z.SetLocalClearance(k.FromMM(.22));z.SetMinThickness(k.FromMM(.2));z.SetPadConnection(k.ZONE_CONNECTION_FULL)
 z.SetZoneName('Renfort BAT')
 contour=k.SHAPE_LINE_CHAIN()
 for x,y in list(pol.exterior.coords)[:-1]:contour.Append(k.VECTOR2I_MM(x,y))
 contour.SetClosed(True);z.AddPolygon(contour)
 b.Add(z)
 b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
 k.SaveBoard(str(cible),b)
 for zone in b.Zones():
  ps=zone.GetFilledPolysList(zone.GetLayer())
  print(dossier,zone.GetNetname(),ps.OutlineCount(),sum(abs(ps.Outline(i).Area()) for i in range(ps.OutlineCount()))/1e12)
 subprocess.run(['kicad-cli','pcb','drc','--schematic-parity','--all-track-errors','--output',str(dossier)+'-drc.rpt',str(cible)],check=True)
