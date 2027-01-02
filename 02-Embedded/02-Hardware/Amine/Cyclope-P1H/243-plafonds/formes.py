"""Recensement indépendant par couples UUID, sans écrire les cartes ni les profils."""
import sys,csv,hashlib,json
from pathlib import Path
import pcbnew as k
import shapely as sh
from collections import Counter
sys.path.insert(0,'../156-distribution')
from cuivre4 import poly
src=Path('../238-druid')
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split())
  for l in r:
   assert len(l)==len(h.split())
   w.writerow(l)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def uid(t):return t.m_Uuid.AsString()
def geom(t,layer):
 q=k.SHAPE_POLY_SET()
 if t.GetClass() in ('PCB_FIELD','PCB_TEXT'):t.TransformTextToPolySet(q,0,100,k.ERROR_OUTSIDE)
 else:t.TransformShapeToPolygon(q,layer,0,100,k.ERROR_OUTSIDE)
 g=sh.union_all(list(poly(q)))
 assert g.area>0,t.GetClass()
 return g
def inspect(name,b):
 pairs={};vias={};types=Counter();texts=set()
 for v in b.GetTracks():
  if v.GetClass()=='PCB_VIA':
   assert v.GetDrillValue()==200000
   diam={v.GetWidth(layer) for layer in (k.F_Cu,k.In1_Cu,k.In2_Cu,k.B_Cu)}
   assert len(diam)==1 and diam<={400000,450000,500000}
   vias[uid(v)]=diam.pop()
 for side,s,m in [('F',k.F_SilkS,k.F_Mask),('B',k.B_SilkS,k.B_Mask)]:
  pads=[];ink=[]
  for f in b.GetFootprints():
   ref=f.GetReference()
   for p in f.Pads():
    if p.IsOnLayer(m):pads.append((ref+'.'+p.GetNumber(),uid(p),geom(p,m)))
   for t in [f.Reference(),f.Value(),*f.GraphicalItems()]:
    if t.GetLayer()==s and (not hasattr(t,'IsVisible') or t.IsVisible()):ink.append((ref,t))
  ink.extend((t.GetText() if t.GetClass()=='PCB_TEXT' else 'PCB',t) for t in b.GetDrawings() if t.GetLayer()==s)
  tree=sh.STRtree([p[2] for p in pads])
  for ref,t in ink:
   kind='Texte' if t.GetClass() in ('PCB_FIELD','PCB_TEXT') else 'Dessin'
   types[kind]+=1
   g=geom(t,s)
   for i in tree.query(g,predicate='dwithin',distance=.1503):
    pad,idp,z=pads[i]
    d=g.distance(z)
    key=tuple(sorted((uid(t),idp)))
    assert key not in pairs
    pairs[key]=[name,side,kind,ref,pad,round(d,7),uid(t),idp]
    if kind=='Texte' and d<.15:texts.add(ref)
 print(name,types,len(texts),len(pairs),len(vias),flush=True)
 assert len(vias)==318 and types['Texte']==168
 return pairs,vias
