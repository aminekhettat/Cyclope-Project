import sys
exec(open(sys.argv[2]).read().split(' k.SaveBoard')[0])
pads=[p for f in b.GetFootprints() for p in f.Pads() if p.IsOnLayer(k.B_Cu)]
for i,p in enumerate(pads):
 for q in pads[:i]:
  if p.GetParentFootprint()!=q.GetParentFootprint() and p.GetNetname()==q.GetNetname() and p.GetBoundingBox().Intersects(q.GetBoundingBox()):raise AssertionError('collision',p.GetParentFootprint().GetReference(),q.GetParentFootprint().GetReference(),k.ToMM(p.GetPosition()),k.ToMM(q.GetPosition()))
