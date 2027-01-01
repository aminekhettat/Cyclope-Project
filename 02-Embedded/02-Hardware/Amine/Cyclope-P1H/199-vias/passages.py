"""Recherche de raccourcis à extrémités libres jusqu’au premier coude extérieur."""
import sys
sys.path.insert(0,'../162-vias')
from chercher import *
b=load(Path('../198-coeur/Coeur'))
with open("Points.csv","w") as out:
 w=csv.writer(out,delimiter=";",lineterminator="\n");w.writerow("Net Ref Pad Couche X Y".split())
 for f in b.GetFootprints():
  for p in f.Pads():
   if p.GetNetname() in ("DVDD","AL1","DOVDD","AVDD"):
    w.writerow([p.GetNetname(),f.GetReference(),p.GetNumber(),b.GetLayerName(f.GetLayer()),*xy(p.GetPosition())])
idx=index(b)
adj=defaultdict(list)
for t in b.GetTracks():
 if isinstance(t,k.PCB_VIA):continue
 for p,q in [(t.GetStart(),t.GetEnd()),(t.GetEnd(),t.GetStart())]:
  adj[t.GetNetname(),t.GetLayer(),xy(p)].append((xy(q),t))
rows=[]
def entree(n,l,a):
 yield a,0
 if len(adj[n,l,a])==1:
  u,s=adj[n,l,a][0]
  yield u,s.GetLength()/1e6
for n,l,t,last,a,c,path,*_ in couples(b):
 if n in ('BAT','VSYS','VBUS','USB5','LX1','LX2','USB_DP','USB_DM','DP','DM'):continue
 old=sum(s.GetLength()/1e6 for s in path)
 for u,left in entree(n,l,a):
  for v,right in (entree(n,l,c) if l==last else [(c,0)]):
   if u==v:continue
   width=max(.13,min(s.GetWidth()/1e6 for s in path))
   p=window(idx,n,l,u,v,width,margin=.153)
   direct=bool(p and p.covers(LineString([u,v])))
   length=Point(u).distance(Point(v))
   rows.append([n,*map(b.GetLayerName,(l,t,last)),*a,*c,*u,*v,width,old+left+right,length,2 if l==last else 1,int(p is not None),int(direct)])
with open('Passages.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Net Origine Transit Fin x1 y1 x2 y2 x3 y3 x4 y4 Largeur Ancien Direct Gain_vias Couloir Segment'.split());w.writerows(rows)
print(len(rows),sum(r[-2] for r in rows),sum(r[-1] for r in rows))
# C18 se raccorde à un via à trois couches, absent des couples simples.
points=[(88.45,70.95),(89.3,70.95),(89.95,70.3),(91.05,70.3),(92.05,71.75)]
res=[]
for depart in points:
 for arrivee in [(90.15,75.),(89.65,75.5),(89.65,76.8),(91.55,76.95),(93.4,76.55)]:
  for w in (.13,.18,.24):
   p=window(idx,'DVDD',k.B_Cu,depart,arrivee,w,margin=.153)
   res.append([*depart,*arrivee,w,int(p is not None),int(bool(p and p.covers(LineString([depart,arrivee]))))])
with open('Condensateur.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('X Y U V Largeur Couloir Direct'.split());w.writerows(res)
print('C18',sum(r[-2] for r in res),sum(r[-1] for r in res))
