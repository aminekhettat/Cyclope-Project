import sys
sys.path.insert(0,'../170-lx')
from lx import *
if __name__=='__main__':
 b=load(base)
 for t in b.GetTracks():
  if t.GetNetname()!='AL1':continue
  if isinstance(t,k.PCB_VIA):print('via',xy(t.GetPosition()));continue
  print(b.GetLayerName(t.GetLayer()),xy(t.GetStart()),xy(t.GetEnd()),t.GetWidth()/1e6)
