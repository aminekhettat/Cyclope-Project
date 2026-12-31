"""Criblage géométrique des plages, des pistes et des passages de sonde."""
import pcbnew as k,shapely as sh,csv,itertools,collections
b=k.LoadBoard('KiCad/Continuite/Principal.kicad_pcb')
def xy(v):return tuple(k.ToMM(v))
def export(n,fields,rows):
 with open(n+'.csv','w',newline='') as f:
  w=csv.writer(f,delimiter=';');w.writerow(fields.split());w.writerows(rows)
pads=[];diff=[];sondes=[];corps=[]
for f in b.GetFootprints():
 ref=f.GetReference()
 for l in [k.F_Cu,k.B_Cu]:
  for p in f.Pads():
   if not p.IsOnLayer(l):continue
   polys=p.GetEffectivePolygon(l)
   for i in range(polys.OutlineCount()):
    c=polys.Outline(i)
    g=sh.Polygon([xy(c.CPoint(j)) for j in range(c.PointCount())]).buffer(0)
    pads.append((g,ref+'.'+p.GetNumber(),p.GetNetname(),l))
  points=[xy(v) for i in f.GraphicalItems() if i.GetLayer()==(k.F_CrtYd if l==k.F_Cu else k.B_CrtYd) and hasattr(i,'GetStart') and not isinstance(i,k.PCB_TEXT) for v in (i.GetStart(),i.GetEnd())]
  if points and ref!='U4' and not ref.startswith('TP'):corps.append((sh.MultiPoint(points).convex_hull,ref,l))
corps.append((sh.box(89,63,107,82.45),'U4-blindage',k.F_Cu))
for (g,r,n,l),(h,s,m,j) in itertools.combinations(pads,2):
 if l==j and n!=m and g.distance(h)<.3:diff.append((r,s,round(g.distance(h),6),g.distance(h)<.149999))
export('plages','plage1 plage2 ecart_mm sous_150um',sorted(diff,key=lambda x:x[2]))
print(len(diff),sum(x[-1] for x in diff),sorted(diff,key=lambda x:x[2])[:3])
for g,r,n,l in pads:
 if not r.startswith('TP'):continue
 a=g.centroid;x,y=a.coords[0]
 d,s=min([(a.distance(h),q) for h,q,j in corps if l==j]+[(a.distance(h),q) for h,q,m,j in pads if l==j and q!=r])
 sondes.append((r,n.split('/')[-1],b.GetLayerName(l),round(x,4),round(y,4),s,round(d,4),round(d-.4,4)))
export('sondes','ref net face x_mm y_mm voisin rayon_libre_mm marge_0.8_mm',sorted(sondes))
print(len(sondes),sorted(sondes,key=lambda x:x[-1])[:2])
c=collections.Counter()
for t in b.GetTracks():
 if isinstance(t,k.PCB_VIA):c['via',k.ToMM(t.GetDrillValue()),k.ToMM(t.GetWidth(k.F_Cu))]+=1
 else:c[b.GetLayerName(t.GetLayer()),0,k.ToMM(t.GetWidth())]+=1
export('geometrie','couche trou_mm largeur_mm nombre',[(*key,v) for key,v in sorted(c.items())])
print(b.GetCopperLayerCount(),k.ToMM(b.GetDesignSettings().GetBoardThickness()),sum(c.values()))
