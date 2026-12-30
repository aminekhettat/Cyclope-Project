"""Longueur sur B.Cu dont l'axe est à l'extérieur du plan adjacent."""
import pcbnew as k, shapely as sh, csv
from plans import zone
with open('references.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['variante','net','reference','longueur_B_mm','hors_plan_mm'])
 for name in ['Partage','Couloir','Plein']:
  b=k.LoadBoard('KiCad/'+name+'/Principal.kicad_pcb')
  z=next(z for z in b.Zones() if z.GetLayer()==(k.In2_Cu if name=='Partage' else k.In4_Cu) and z.GetNetname() in ['V33','GND'])
  g=zone(z)
  for n in ('DP','DM','USB_DP','USB_DM','PCLK','CPCLK','CMCLK','MCLK_ESP'):
   lines=[sh.LineString([k.ToMM(t.GetStart()),k.ToMM(t.GetEnd())]) for t in b.GetTracks() if not isinstance(t,k.PCB_VIA) and t.GetLayer()==k.B_Cu and t.GetNetname().split('/')[-1]==n]
   w.writerow([name,n,z.GetNetname(),round(sum(t.length for t in lines),4),round(sum(t.difference(g).length for t in lines),4)])
