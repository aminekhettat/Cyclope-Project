"""Lecture STEP AP214 Espressif via Gmsh 5.0.0 et OpenCASCADE."""
import csv,hashlib,sys,gmsh as g
from pathlib import Path
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=='02e192087a1a2268ccbe7bf667ef04884370fc76c994484bf85654dfa7407ef6'
g.initialize()
g.option.setNumber('General.Terminal',0)
occ=g.model.occ
vol=occ.importShapes(str(src))
occ.synchronize()
assert len(vol)==234
def box(v):
    return [round(x,5)+0.0 for x in occ.getBoundingBox(*v)]
boxes=[box(e) for e in vol]
assert [round(x,4) for x in g.model.getBoundingBox(-1,-1)]==[0,0,0,18,25.5,3.1]
assert [1.1,1.05,.8,16.9,18.65,3.1] in boxes
with open('solides.csv','w') as f:
    w=csv.writer(f,delimiter=';',lineterminator='\n')
    w.writerow('solide xmin ymin zmin xmax ymax zmax'.split())
    for e,b in zip(vol,boxes):w.writerow([e[1],*b])
g.finalize()
