"""Recherche de tronçons élargissables en conservant les plans et les axes."""
import sys,tempfile,shutil
sys.path.insert(0,'../156-distribution')
from largeur import *
src=Path('../159-passage/Passage')
file='Cyclope.kicad_pcb'
def calc(b,nets=('AL1','AL2','DOVDD','DVDD','BAT','VSYS','VBUS','USB5')):
 for net in nets:
  for l in (k.F_Cu,k.In2_Cu,k.B_Cu):
   for t,p,w in axes(b,net,l):
    old=t.GetWidth()//1000
    if max(w)<old+60:continue
    for i,(a,c) in enumerate(zip(p,p[1:])):
     w[i]=min(w[i],int(2000*min(min(x.x-77,127.5-x.x,x.y-63.5,82.05-x.y) for x in (a,c))))
    w=np.maximum(w,old)
    if max(w)<old+60:continue
    yield net,l,t,p,w,old
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as d:
  folder=Path(d)/'pcb'
  shutil.copytree(src,folder)
  b=k.LoadBoard(str(folder/file))
  for net,l,t,p,w,old in calc(b):
   if len(w)>=6:print(net,b.GetLayerName(l),xy(t.GetStart()),xy(t.GetEnd()),old,len(w),round(np.mean(w)),max(w))
