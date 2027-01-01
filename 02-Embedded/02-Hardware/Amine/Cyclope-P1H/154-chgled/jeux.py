"""Distance du cercle de cuivre aux pastilles rectangulaires arrondies en coordonnées locales."""
import pcbnew as k, math,csv
b=k.LoadBoard('KiCad/Cyclope.kicad_pcb')
with open('Jeux.csv','w') as stream:
 w=csv.writer(stream,delimiter=';',lineterminator='\n')
 w.writerow(['Via','X_mm','Y_mm','Pastille','Rayon_angle_mm','Jeu_cuivre_mm','Jeu_trou_mm'])
 for net,x,y,ref,num in [('SCK',112.685,65.3545,'C2','2'),('CHGLED',113.1435,65.667,'SW1','2'),('VRTC',80.6,65.8,'U151','6'),('VRTC',122.27,67.184,'U109','3')]:
  t,=[t for t in b.GetTracks() if isinstance(t,k.PCB_VIA) and t.GetNetname()==net and t.GetPosition()==k.VECTOR2I_MM(x,y)]
  p=min((p for p in b.FindFootprintByReference(ref).Pads() if p.GetNumber()==num),key=lambda p:(p.GetPosition()-t.GetPosition()).EuclideanNorm())
  assert p.GetShape() in (k.PAD_SHAPE_RECT,k.PAD_SHAPE_ROUNDRECT)
  r=p.GetRoundRectCornerRadius() if p.GetShape()==k.PAD_SHAPE_ROUNDRECT else 0
  a=math.radians(p.GetOrientationDegrees())
  dx,dy=t.GetPosition()-p.GetPosition()
  d=math.hypot(max(0,abs(dx*math.cos(a)-dy*math.sin(a))-p.GetSize().x/2+r),max(0,abs(dx*math.sin(a)+dy*math.cos(a))-p.GetSize().y/2+r))-r
  g=(d-t.GetWidth(k.F_Cu)/2)/1e6
  h=(d-t.GetDrill()/2)/1e6
  w.writerow([net,x,y,ref+'.'+num,r/1e6,round(g,6),round(h,6)])
  assert g>=.15 and h>=.25,(ref,g,h)
