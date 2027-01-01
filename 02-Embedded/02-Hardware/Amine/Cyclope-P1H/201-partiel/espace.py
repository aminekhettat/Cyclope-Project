import sys
sys.path.insert(0,'../179-diagonale')
from essai179 import *
from largeur import axes
base=Path('../179-diagonale/Diagonale')
def diagnostic():
 b=load(base)
 for net in ('DVDD','AL1'):
  rows=[]
  for l in (k.F_Cu,k.In2_Cu,k.B_Cu):
   for t,p,w in axes(b,net,l):
    old=t.GetWidth()//1000
    for i,(a,c) in enumerate(zip(p,p[1:])):
     lim=int(2000*min(min(x.x-77.01,127.49-x.x,x.y-63.51,82.04-x.y) for x in (a,c)))
     w[i]=max(old,min(w[i],lim))
    gain=sum((1/old-1/u)*1000 for u in w)*p[0].distance(p[1])
    rows.append([net,b.GetLayerName(l),*xy(t.GetStart()),*xy(t.GetEnd()),old,min(w),max(w),round(gain,4)])
  with open(net+'.csv','w') as f:
   writer=csv.writer(f,delimiter=';',lineterminator='\n');writer.writerow('Net Couche x y u v Initial_um Min_um Max_um Gain_carres'.split());writer.writerows(rows)
if __name__=='__main__':diagnostic()
