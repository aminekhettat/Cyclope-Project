"""Projection des axes, hors pastilles, et masse différentielle du cuivre BAT."""
from cuivre4 import *
from scenarios import table,rows
nets=['USB_DP','DP','USB_DM','DM','SDA','SCK','MCLK','MCLK_ESP','LX1','LX2']
nets+=[p+n for p in ('A_','') for n in ['D'+str(i) for i in range(8)]+['PCLK','HREF','VSYNC']]
summary=[];details=[];delta=0
for rev,folder in [(155,'../155-serigraphie/'),(156,'')]:
 b=k.LoadBoard(folder+'KiCad/Cyclope.kicad_pcb')
 bat=copper(b,'BAT')[0]
 if rev==155:original=bat
 else:
  for i,(before,after) in enumerate(zip(original,bat)):
   mg=(after.area-before.area)*[.035,.018,.018,.035][i]*8.96
   print(b.GetLayerName(layers[i]),'mg',round(mg,5))
   delta+=mg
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
assert all(a[1:]==b[1:] for a,b in zip(summary,summary[len(nets):]))
table('Masse','Cas Pack_g PCBA_avant_g H155_g Delta_BAT_mg H156_g Marge_g',[[r['Cas'],r['Pack_g'],r['PCBA_g'],m,delta,m+delta/1000,50-m-delta/1000] for r in rows('../154-chgled/Masse.csv') for m in [float(r['Total avec mesure g'])]])
