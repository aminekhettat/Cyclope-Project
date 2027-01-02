from base import *
b=build()
tracks=b.GetTracks()
keep=[];removed=[]
for t in tracks:
 if not isinstance(t,k.PCB_VIA) and t.GetWidth()<130000:t.SetWidth(130000)
def route(n,l,cond,points):
 old=[t for t in tracks if t not in removed and not isinstance(t,k.PCB_VIA) and t.GetLayer()==l and t.GetNetname()==n and cond(*xy(t.GetStart()),*xy(t.GetEnd()))]
 assert old,n
 removed.extend(old)
 for a,z in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(l);t.SetNet(b.FindNet(n));t.SetWidth(130000)
  t.SetStart(pt(*a));t.SetEnd(pt(*z));b.Add(t);keep.append(t)
from deplacer import translation
translation(b,tracks,k,pt,xy)
route('GPIO12',6,lambda x,y,u,v:max(y,v)>81,[(97.4,81.1),(98.45,82.15),(106.33,82.15),(106.50,81.98),(120.77,81.98),(123.8,78.95)])
route('GPIO13',6,lambda x,y,u,v:max(y,v)>81,[(97.9,80.8),(98.96,81.86),(106.21,81.86),(106.38,81.69),(120.36,81.69),(122.9,79.15)])
route('EN_CORE',6,lambda x,y,u,v:max(y,v)>81.2,[(100.2,81),(100.77,81.57),(106.09,81.57),(106.26,81.4),(119.752,81.4),(120,81.152)])
route('ESP_EN',6,lambda x,y,u,v:min(x,u)>=97.55 and max(y,v)>82.3,[(97.55,82.3),(97.69,82.44),(105.37,82.44),(105.48,82.33),(106.052,82.33),(106.242,82.52)])
route('SDA',6,lambda x,y,u,v:min(x,u)>=103.65 and max(y,v)>81,[(103.65,81.3),(103.70,81.25),(105.98,81.25),(106.12,81.11),(115.59,81.11),(116.5,80.2)])
for t in removed:b.Delete(t)
b.BuildConnectivity()
save(b)
