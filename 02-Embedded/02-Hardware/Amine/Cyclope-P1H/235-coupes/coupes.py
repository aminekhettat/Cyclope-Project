"""Sections uniques séparant toutes les bornes, cuivre de H227 en lecture seule."""
import sys,ast
from pathlib import Path
sys.path.insert(0,'../232-courant')
from extraction import *
from shapely.geometry import LineString
b=k.LoadBoard('../227-sda/Liaisons/Cyclope.kicad_pcb')
def read(name):
 with open('../232-courant/'+name+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
data={v.targets[0].id:ast.literal_eval(v.value) for v in ast.parse(Path('../156-distribution/thermique.py').read_text()).body if isinstance(v,ast.Assign)}
out=[]
for net,x,y,dx,dy in [('VBUS',110.475,70.025,1,1),('VBUS',110,70.05,0,1),('USB5',111,73.30,0,1),('BAT',108.45,66.8,1,1)]:
 area,holes,pads=copper(b,net)
 if x==110.475:
  from shapely.ops import nearest_points
  edge=area[3].boundary
  a,c=nearest_points(edge.intersection(sh.box(109.95,69.7,110.85,70)),edge.intersection(sh.box(109.95,70.08,110.85,70.3)))
  tracks=[LineString([xy(t.GetStart()),xy(t.GetEnd())]).buffer(t.GetWidth()/2e6,quad_segs=512) for t in b.GetTracks() if t.GetNetname()==net and t.GetLayer()==layers[3] and t.GetClass()=="PCB_TRACK"]
  fine=sh.union_all(tracks).boundary
  aa,cc=nearest_points(fine.intersection(sh.box(109.95,69.7,110.85,70)),fine.intersection(sh.box(109.95,70.08,110.85,70.3)))
  print("Controle fin",aa,cc,aa.distance(cc),flush=True)
  assert abs(aa.distance(cc)-a.distance(c))<.001
  print(a,c,a.distance(c),flush=True)
  x,y=(a.x+c.x)/2,(a.y+c.y)/2
  dx,dy=(c.x-a.x)/a.distance(c),(c.y-a.y)/a.distance(c)
 line=LineString([(x-200*dx,y-200*dy),(x+200*dx,y+200*dy)])
 cuts=[(j,g.intersection(line)) for j,g in enumerate(area) if g.intersects(line)]
 print(net,[(j,str(g)[:180]) for j,g in cuts],flush=True)
 assert len(cuts)==1 and cuts[0][1].geom_type=='LineString'
 assert not any(h.intersects(line) for h in holes)
 j,cut=cuts[0]
 assert cut.distance(sh.Point(x,y))<1e-6
 w=cut.length
 def side(name):
  def value(g):
   assert not line.intersects(g)
   return np.sign((g.centroid.x-x)*dy-(g.centroid.y-y)*dx)
  signs={value(g) for n in name.split() for _,g in pads[n]}
  assert len(signs)==1
  return signs.pop()
 for r in read('Synthese'):
  if r['Net']!=net:continue
  assert side(r['Source'])*side(r['Charge'])==-1
  fab=r['Fab']
  t=14 if fab=='J' and j==2 else 30
  for mode,a in [('Service',float(r['Eff_service_A'])),('Contrainte',float(r['Eff_A']))] if net=='BAT' else [('Active',float(r['Eff_service_A'])),('Seule',float(r['Continu_charge_A']))]:
   assert data['I10'][0]<=a<=data['I10'][-1]
   need=np.interp(a,data['I10'],data['S'])
   s=w*.8*t/.64516
   lim=np.interp(s,data['S'],data['I10']) if 5<=s<=100 else None
   row=[fab,net,mode,'F In1 In2 B'.split()[j],x,y,w,.8*w,t,s,a,need,need*.64516/t,need*.64516/(.8*w),lim,lim-a if lim else None]
   out.append([round(float(v),9) if v!=None and not isinstance(v,str) else v for v in row])
assert len(out)==16
with open('Coupes.csv','w') as f:
 z=csv.writer(f,delimiter=';',lineterminator='\n')
 z.writerow('Fab Net Mode Couche X_mm Y_mm CAO_mm Test_mm Test_um Section_mil2 Eff_A Cible_mil2 W_fin_requis_mm T_requis_um I10_A Marge_A'.split())
 z.writerows(out)
