"""Comparer la résistance du cuivre interne avant et après insertion des commandes."""
import sys,csv
sys.path.insert(0,'../31-batterie')
from plans import zone,k,sh,carres,np
with open('plans.csv','w') as f:
 w=csv.writer(f,delimiter=';')
 w.writerow(['lot','net','arrivee','pas_mm','carres','R18_mOhm'])
 for lot,d in [(49,'../49-capteur/KiCad/Pilotage'),(50,'KiCad/Commandes')]:
  board=k.LoadBoard(d+'/Principal.kicad_pcb')
  for net,a,exits in [('BAT',(137,220),[(751,95)]),('VIO',(288,157),[(138,196),(263,334),(274,361)]),('V33',(728,337),[(159,29)])]:
   g=zone(next(z for z in board.Zones() if z.GetNetname().split('/')[-1]==net))
   vias=[tuple(round((i-o)*20) for i,o in zip(k.ToMM(t.GetPosition()),(79,63))) for t in board.GetTracks() if isinstance(t,k.PCB_VIA) and t.GetNetname().split('/')[-1]==net]
   assert a in vias and set(exits)<=set(vias)
   for h in (.1,.05):
    x0,y0,x1,y1=g.bounds
    y,x=np.mgrid[y0+h/2:y1:h,x0+h/2:x1:h]
    def disque(i,j):return (x-79-i*.05)**2+(y-63-j*.05)**2<=.2**2
    mask=sh.contains_xy(g,x,y)
    for b in exits:
     n=carres(mask,disque(*a),disque(*b))
     row=[lot,net,str(b),h,round(n,5),round(n*17.24/18,5)]
     print(*row,flush=True);w.writerow(row)
