"""Comparer la distance des perçages aux enveloppes CMS, y compris à potentiel égal."""
import csv,math,pcbnew as k
def points(path):
 b=k.LoadBoard(path+'KiCad/Cyclope.kicad_pcb')
 rect=[]
 for f in b.GetFootprints():
  for p in f.Pads():
   if p.GetDrillSize().x or not (p.IsOnLayer(k.F_Cu) or p.IsOnLayer(k.B_Cu)):continue
   q=p.GetBoundingBox()
   rect.append((q.GetLeft(),q.GetRight(),q.GetTop(),q.GetBottom(),f.GetReference()+'.'+p.GetNumber(),p.GetNetname()))
 for t in b.GetTracks():
  if not isinstance(t,k.PCB_VIA):continue
  pt=t.GetPosition();x,y=pt.x,pt.y
  d,p,n=min((math.hypot(max(0,l-x,x-r),max(0,u-y,y-v)),p,n) for l,r,u,v,p,n in rect)
  yield (t.GetNetname(),x/1e6,y/1e6,p,n,round((d-t.GetWidth(k.F_Cu)/2)/1e6,5),round((d-t.GetDrill()/2)/1e6,5))
a=set(points('../139-gpio13/'))
with open('Percages.csv','w') as stream:
 w=csv.writer(stream,delimiter=';',lineterminator='\n')
 w.writerow(['Via','X_mm','Y_mm','Pastille_proche','Réseau_CMS','Anneau_CMS_mm','Trou_CMS_mm','Changement'])
 for row in sorted(points(''),key=lambda r:r[-1]):
  w.writerow([*row,int(row not in a)])
