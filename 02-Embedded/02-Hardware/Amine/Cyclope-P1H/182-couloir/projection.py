from couloir import *
a,b=load(base),load(dest)
assert b.GetCopperLayerCount()==4 and b.GetDesignSettings().GetBoardThickness()==1000000
v0,v1=[copper(q,'V33')[0][2] for q in (a,b)]
loss=v0.difference(v1)
delta=copper(b,'AL1')[0][2].difference(copper(a,'AL1')[0][2])
keep,=[p for zone in b.FindFootprintByReference('U4').Zones() for p in poly(zone.Outline())]
print('Antenne',delta.distance(keep),'Bord haut',delta.bounds[1]-63)
assert delta.distance(keep)>0 and delta.bounds[1]>=63.5
rows=[]
for t in b.GetTracks():
 if t.GetLayer()!=k.B_Cu or isinstance(t,k.PCB_VIA):continue
 path=LineString([xy(t.GetStart()),xy(t.GetEnd())])
 trace=path.buffer(t.GetWidth()/2e6)
 rows.append([t.GetNetname(),*xy(t.GetStart()),*xy(t.GetEnd()),path.difference(v0).length,path.difference(v1).length,trace.intersection(loss).area])
with open('Projection.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Net X Y U V Hors_avant_mm Hors_apres_mm Perte_mm2'.split());w.writerows(sorted(rows))
bad=[r for r in rows if r[-1]>1e-8]
print('Pistes affectées',len(bad),bad[:6])
