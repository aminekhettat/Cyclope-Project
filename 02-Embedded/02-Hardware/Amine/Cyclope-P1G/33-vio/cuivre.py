"""Relever les deux accès vias et la zone VIO entre le LDO et la nappe."""
import sys,csv,math
from pathlib import Path
sys.path.insert(0,'../31-batterie')
from plans import zone,k,sh,carres,np
r=[]
with open('cuivre.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['profil','pas_mm','carres','acces_mm','R20_mOhm'])
 for a in ('temoin','reserve'):
  b=k.LoadBoard('KiCad/'+a+'/Principal.kicad_pcb')
  g=zone(next(z for z in b.Zones() if z.GetNetname()=='VIO'))
  nets=[t for t in b.GetTracks() if t.GetNetname()=='VIO']
  vias=[k.ToMM(t.GetPosition()) for t in nets if isinstance(t,k.PCB_VIA)]
  assert len(vias)==9 and all(g.covers(sh.Point(p)) for p in vias)
  def mm(p):return (79+p[0]*.05,63+p[1]*.05)
  def acces(ref,pad,points):
   assert b.FindFootprintByReference(ref).FindPadByNumber(pad).HitTest(k.VECTOR2I_MM(*mm(points[0])))
   total=0
   for u,v in zip(points,points[1:]):
    p,q=mm(u),mm(v)
    t=next(t for t in nets if not isinstance(t,k.PCB_VIA) and math.dist(k.ToMM(t.GetStart()),p)<.001 and math.dist(k.ToMM(t.GetEnd()),q)<.001)
    assert t.GetWidth()==180000
    total+=math.dist(p,q)
   assert any(math.dist(q,v)<.001 for v in vias)
   return total,q
  l,p=acces('U202','5',[(300,157),(288,157)])
  m,q=acces('J2','11',[(117,205),(129,205),(138,196)])
  for h in (.1,.05):
   y,x=np.mgrid[63+h/2:83.5:h,79+h/2:98:h]
   def disque(a,b):return (x-a)**2+(y-b)**2<=.2**2
   n=carres(sh.contains_xy(g,x,y),disque(*p),disque(*q))
   rho=17.24*(n/18+(l+m)/(.18*35)+2/(math.pi*.2*18))
   print(a,h,n,l+m,rho,flush=True)
   w.writerow([a,h,n,l+m,rho])
  r.append(rho)
Path('vio33.cir').write_text(Path('vio33.modele').read_text().replace('RESISTANCE',f'if(rev,{r[1]},{r[0]})'))
