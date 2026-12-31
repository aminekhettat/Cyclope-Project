"""Résistance entre deux vias sur le seul cuivre In2."""
import sys,csv
sys.path.insert(0,'../31-batterie')
from plans import zone,k,sh,carres,np
b=k.LoadBoard('KiCad/Quatre/Principal.kicad_pcb')
with open('plans.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['net','depart','arrivee','pas_mm','carres','R18_mOhm'])
 for net,a,c,mailles in [('BAT',(85.85,74),(116.55,67.75),(.05,.025)),('V33',(115.4,79.83),(86.95,64.45),(.05,.04)),('VIO',(93.4,70.85),(92.7,81.05),(.025,.0125))]:
  tracks=[t for t in b.GetTracks() if t.GetNetname().split('/')[-1]==net]
  vias={k.ToMM(t.GetPosition()):k.ToMM(t.GetWidth(k.In2_Cu))/2 for t in tracks if isinstance(t,k.PCB_VIA)}
  assert a in vias and c in vias
  assert all(t.GetDrillValue()==200000 for t in tracks if isinstance(t,k.PCB_VIA) and k.ToMM(t.GetPosition()) in (a,c))
  if net=='VIO':
   g=sh.union_all([sh.LineString([k.ToMM(t.GetStart()),k.ToMM(t.GetEnd())]).buffer(k.ToMM(t.GetWidth())/2) for t in tracks if not isinstance(t,k.PCB_VIA) and t.GetLayer()==k.In2_Cu]+[sh.Point(p).buffer(r) for p,r in vias.items()])
  else:g=zone(next(z for z in b.Zones() if z.GetNetname().split('/')[-1]==net))
  for h in mailles:
   x0,y0,x1,y1=g.bounds
   y,x=np.mgrid[y0+h/2:y1:h,x0+h/2:x1:h]
   def disque(i,j):return (x-i)**2+(y-j)**2<=.15**2
   mask=sh.contains_xy(g,x,y)
   n=carres(mask,disque(*a),disque(*c))
   row=[net,a,c,h,round(n,5),round(n*17.24/18,5)]
   print(*row,flush=True);w.writerow(row)
