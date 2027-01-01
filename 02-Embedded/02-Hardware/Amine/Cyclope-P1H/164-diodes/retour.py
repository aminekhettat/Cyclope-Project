"""Comparer la référence des signaux du bus et la zone d’antenne sur les copies."""
import sys
sys.path.insert(0,"../163-usb")
from region import *
def table(name,head,rows):
 with open(name+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(head.split());w.writerows(rows)
nets=['USB_DP','DP','USB_DM','DM','SDA','SCK','MCLK','MCLK_ESP','LX1','LX2']
nets+=[p+n for p in ('A_','') for n in ['D'+str(i) for i in range(8)]+['PCLK','HREF','VSYNC']]
summary=[];details=[];delta=0
nets+=['CC2','CLR2_N','PWDN','GPIO13','PWROK','GATE_PWDN','SIO_D','ESP_EN','CHGLED','VRTC','BTN2','PWRON']
for rev,folder in [(161,base),(164,Path('Renfort'))]:
 with tempfile.TemporaryDirectory() as d:
  cp=Path(d)/'pcb'
  shutil.copytree(folder,cp);b=k.LoadBoard(str(cp/file))
 f=b.FindFootprintByReference('U4')
 zone,=[p for z in f.Zones() for p in poly(z.Outline())]
 assert zone.bounds==(74.,41.95,122.,62.95)
 outline=sh.polygonize([LineString([xy(d.GetStart()),xy(d.GetEnd())]) for d in b.GetDrawings() if d.GetLayer()==k.Edge_Cuts])
 assert abs(zone.distance(outline)-.05)<1e-6 and outline.area>980
 tracks=list(b.GetTracks())
 vias=[t for t in tracks if isinstance(t,k.PCB_VIA)]
 gnd=sh.union_all([Point(xy(t.GetPosition())) for t in vias if t.GetNetname()=='GND'])
 plane={z.GetLayer():sh.union_all(list(poly(z.GetFilledPolysList(z.GetLayer())))) for z in b.Zones()}
 for net in nets:
  segments=[t for t in tracks if t.GetNetname()==net and not isinstance(t,k.PCB_VIA)]
  assert segments,net
  changes=[Point(xy(v.GetPosition())) for v in vias if v.GetNetname()==net]
  sums=[0.,0.,0.,0.]
  for t in segments:
   l=t.GetLayer()
   assert l!=k.In1_Cu
   path=LineString([xy(t.GetStart()),xy(t.GetEnd())])
   ref=k.In2_Cu if l==k.B_Cu else k.In1_Cu
   uncovered=path.difference(plane[ref])
   holes=sh.union_all([p.buffer(.352,quad_segs=64) for p in changes])
   apart=uncovered.difference(holes).length
   details.append([rev,net,b.GetLayerName(l),*xy(t.GetStart()),*xy(t.GetEnd()),path.length,uncovered.length,apart])
   sums[0]+=path.length;sums[1 if ref==k.In1_Cu else 2]+=uncovered.length;sums[3]+=apart
  summary.append([rev,net,*sums,len(changes),max((gnd.distance(v) for v in changes),default=None)])
table('References','Revision Net Long_mm Hors_GND_mm Hors_V33_mm Hors_halo_mm Vias Distance_via_GND_max_mm',summary)
table('Axes','Revision Net Couche x1 y1 x2 y2 Long_mm Hors_plan_mm Hors_halo_mm',details)
for u,v in zip(summary,summary[len(nets):]):
 if u[1:]!=v[1:]:print(u[1],*[round(v[j]-u[j],5) for j in (2,3,4,5)],u[-1],v[-1])
sys.path.insert(0,'../157-camera')
from cuivre import pins,vias
from collections import Counter
a=load();b=load(Path('Renfort'))
assert [p for p in pins(a) if p[0]!="D2"]==[p for p in pins(b) if p[0]!="D2"] and len(pins(a))==166
old,new=map(vias,(a,b))
assert len(old)==319 and len(new)==318 and set(new)<set(old)
assert list(set(old)-set(new))==[('USB_DP',(119.3,71.8),200000,400000)]
count=Counter(n for n,*_ in new)
table('Vias','Net H161 H164 Gain_pct',[[n,v,count[n],100*(v-count[n])/v] for n,v in sorted(Counter(n for n,*_ in old).items())])
for q in (a,b):
 print([(f.GetReference(),p.GetNumber()) for f in q.GetFootprints() for p in f.Pads() if p.GetNetname()=='USB_DP'])
