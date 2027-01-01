"""Comparer la distance des perçages aux enveloppes CMS, y compris à potentiel égal."""
import csv,math,pcbnew as k
def points(path):
 b=k.LoadBoard(path+'KiCad/Cyclope.kicad_pcb')
 rect=[]
 for f in b.GetFootprints():
  for p in f.Pads():
   if p.GetDrillSize().x or not (p.IsOnLayer(k.F_Cu) or p.IsOnLayer(k.B_Cu)):continue
   q=p.GetBoundingBox()
   if f.GetReference()=="R13":
    assert p.GetShape() in (k.PAD_SHAPE_ROUNDRECT,k.PAD_SHAPE_RECT)
    a=math.radians(p.GetOrientationDegrees())
    rect.append((p.GetPosition().x,p.GetPosition().y,p.GetSize().x/2,p.GetSize().y/2,f.GetReference()+'.'+p.GetNumber(),p.GetNetname(),math.cos(a),math.sin(a)))
    continue
   rect.append((q.GetLeft(),q.GetRight(),q.GetTop(),q.GetBottom(),f.GetReference()+'.'+p.GetNumber(),p.GetNetname()))
 for t in b.GetTracks():
  if not isinstance(t,k.PCB_VIA):continue
  pt=t.GetPosition();x,y=pt.x,pt.y
  def gap(l,r,u,v,p,n,*angle):
   if not angle:return math.hypot(max(0,l-x,x-r),max(0,u-y,y-v)),p,n
   # Rectangle orienté englobant les angles arrondis.
   c,s=angle
   return math.hypot(max(0,abs(c*(x-l)-s*(y-r))-u),max(0,abs(s*(x-l)+c*(y-r))-v)),p,n
  d,p,n=min(gap(*pad) for pad in rect)
  yield (t.GetNetname(),x/1e6,y/1e6,p,n,round((d-t.GetWidth(k.F_Cu)/2)/1e6,5),round((d-t.GetDrill()/2)/1e6,5))
a=set(points('../152-gpio12/'))
with open('Percages.csv','w') as stream:
 w=csv.writer(stream,delimiter=';',lineterminator='\n')
 w.writerow(['Via','X_mm','Y_mm','Pastille_proche','Réseau_CMS','Anneau_CMS_mm','Trou_CMS_mm','Changement'])
 for row in sorted(points(''),key=lambda r:r[-1]):
  w.writerow([*row,int(row not in a)])
