"""Comparer l’occupation réelle de la nomenclature à la découpe du témoin."""
from pathlib import Path
src=Path('../18-integration/emprise.py').read_text()
exec(src[:src.index('catalog=')])
ancien={f.GetReference():f for f in board.GetFootprints()}
rows=[]
for r in read('nomenclature.csv'):
 ref=r['Repère'];a,b=r['Empreinte'].split(':')
 d=Path('KiCad' if a in ('P1A','Cyclope','Boutons') else lib)/(a+'.pretty')
 f=k.FootprintLoad(str(d),b);zone=surface(f)
 if not zone.area:
  bb=f.GetBoundingBox(False,False)
  from shapely import box
  zone=box(*xy(bb.GetOrigin()),*xy(bb.GetEnd()))
  mode='rectangle'
 else:mode='courtyard'
 if ref in ('U4','J1','J2','J3'):
  zone=surface(ancien[ref]).intersection(contour)
  mode='découpé'
 assert zone.area>0,ref
 rows.append(dict(repère=ref,méthode=mode,surface_mm2=round(zone.area,4)))
save('surface.csv',rows)
S=sum(x['surface_mm2'] for x in rows)
print(S,2*contour.area,S/(2*contour.area),sorted(rows,key=lambda x:-x['surface_mm2'])[:10])
