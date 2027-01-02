from pathlib import Path
src=Path('../304-anneaux/optimiser.py').read_text()
src=src.replace('H304','H305').replace('50000,500001','50000,450001').replace('time_limit=240','time_limit=110')
src=src.replace('for f in b.GetFootprints():',"""mobiles={}
for f in b.GetFootprints():
 ref=f.GetReference()
 if ref in 'C20 R13 C25 C27 C31 C6 C26 R56 C2 C601 R21 C1 R36 R152 C11 R113'.split():
  assert not f.IsLocked(),ref
  m=node(ref,xy(f.GetPosition()))
  for j in m:bounds[j]=(-.065,.065);cost[j+1]=20
  mobiles[ref]=m""")
src=src.replace('  D=g.distance(h)',"""  fp=mobiles.get(s.GetParentFootprint().GetReference()) if typ=='pad' else None
  D=g.distance(h)""")
src=src.replace('if kind==\'via\' or not h.contains(Point(p)):anchor(m)',"""if fp:together(m,fp)
       elif kind=='via' or not h.contains(Point(p)):anchor(m)""")
src=src.replace('other or [(e,None)]','other or [(e,fp)]')
src=src.replace('print(moved)',"""print(moved)
for ref,m in mobiles.items():
 d=pt(*delta(m))
 if d.x or d.y:
  print('Déplacement',ref,xy(d))
  b.FindFootprintByReference(ref).Move(d)""")
Path('optimiser.py').write_text(src)
