def translation(b,tracks,k,pt,xy):
 def shift(n,l,x,y):
  if n=='V33' and 110.8<=x<=115.2 and 80.84<=y<=80.96:
   return x,y-.21
  if n=='CLR2_N' and 104.9<=x<=108 and 80.85<=y<=81.19:return x,y-.22
  if n=='IO45_PD' and x==104.378 and 81<=y<=81.13:return x,y-.22
  if n=='BOOT' and x==105.65 and 80.77<=y<=80.95:return x,y-.22
  return x,y
 for t in tracks:
  n=t.GetNetname();l=t.GetLayer()
  if isinstance(t,k.PCB_VIA):t.SetPosition(pt(*shift(n,l,*xy(t.GetPosition()))))
  else:
   t.SetStart(pt(*shift(n,l,*xy(t.GetStart()))));t.SetEnd(pt(*shift(n,l,*xy(t.GetEnd()))))
