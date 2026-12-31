"""Reprojeter les corps KiCad sur le repère du produit des lots 07 et 24."""
import pcbnew as k,csv,math
b=k.LoadBoard('KiCad/Marge/Principal.kicad_pcb')
def xy(v):return k.ToMM(v)
# Épaisseurs réservées en mm. Les bornes mécaniques du fabricant restent à confirmer.
hs={'U2':.8,'C36':1.9,'C37':1.0,'Q2':1.0,'J1':3.2,'J2':1.9,'J3':8.5,'U4':3.2,'L1':1.1,'D9':1.0,'U103':1.2,'U401':1.2,'U303':1.1}
with open('corps.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow('ref empreinte face X Y Z dx dy dz origine'.split())
 for p in sorted(b.GetFootprints(),key=lambda x:x.GetReference()):
  r=p.GetReference();fp=str(p.GetFPID().GetLibItemName())
  x,y=xy(p.GetPosition())
  face='B' if p.IsFlipped() else 'F'
  h=hs.get(r,1.3 if fp.startswith('SOT') else .7 if '0402' in fp else 1.4 if '1206' in fp or '0805' in fp else 1.)
  pts=[xy(v) for i in p.GraphicalItems() if i.GetLayer() in (k.F_Fab,k.B_Fab) and hasattr(i,'GetStart') and not isinstance(i,k.PCB_TEXT) for v in (i.GetStart(),i.GetEnd()) if i.GetStart()!=i.GetEnd() and v.x>70000000]
  origin='Fab'
  if r.startswith('TP') or r in ('J4','J5'):
   origin='plages';h=.035
   pts=[]
   for pad in p.Pads():
    bb=pad.GetBoundingBox();pts.extend([xy(bb.GetOrigin()),xy(bb.GetEnd())])
  if r=='U4':origin='blindage lot 24';x,y=98,72.725;dx,dz=18,19.45
  elif len(pts)>1 and max(a for a,c in pts)-min(a for a,c in pts)>.1 and max(c for a,c in pts)-min(c for a,c in pts)>.1:
   (a,c),(u,v)=[(min(q),max(q)) for q in zip(*pts)]
   x,y,dx,dz=(a+c)/2,(u+v)/2,c-a,v-u
  else:
   origin='estimation'
   dx,dz=(1.6,2.9) if fp.startswith('SOT') else {'U102':(2,2),'U101':(3,3),'U401':(4.4,5)}[r]
   if abs(p.GetOrientationDegrees())==90:dx,dz=dz,dx
  assert .1<dx<21 and .1<dz<21,(r,dx,dz)
  w.writerow([r,fp,face,*[round(q,5) for q in (x-70,2.5196+h/2 if p.IsFlipped() else 1.5-h/2,70-y,dx,h,dz)],origin])
# Contrôle du repère et du contour repris dans le fichier Blender.
contour=[(float(r['X_mm']),float(r['Z_mm'])) for r in csv.DictReader(open('../07-usb/contour.csv'),delimiter=';')]
def proj(v):
 x,y=xy(v);return round(x-70,5),round(70-y,5)
edges=[frozenset((proj(g.GetStart()),proj(g.GetEnd()))) for g in b.GetDrawings() if g.GetLayer()==k.Edge_Cuts]
assert len(edges)==len(contour) and set(edges)=={frozenset((a,c)) for a,c in zip(contour,contour[1:]+contour[:1])}
assert k.ToMM(b.GetDesignSettings().GetBoardThickness())==1.0196
