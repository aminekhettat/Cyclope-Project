from base import *
b=build()
tracks=b.GetTracks()
keep=[]
for t in tracks:
 if not isinstance(t,k.PCB_VIA) and t.GetWidth()<130000:t.SetWidth(130000)
def route(n,l,cond,points):
 old=[t for t in tracks if not isinstance(t,k.PCB_VIA) and t.GetLayer()==l and t.GetNetname()==n and cond(*xy(t.GetStart()),*xy(t.GetEnd()))]
 assert old,n
 for t in old:b.Remove(t)
 for a,z in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(l);t.SetNet(b.FindNet(n));t.SetWidth(130000)
  t.SetStart(pt(*a));t.SetEnd(pt(*z));b.Add(t);keep.append(t)
route('VRTC',6,lambda x,y,u,v:min(y,v)<64,[(82.075,64.974999),(83.479999,63.57),(120.6875,63.57),(121.965,64.8475)])
route('CHGLED',2,lambda x,y,u,v:min(y,v)<64,[(77.75,67.6),(77.75,63.89),(78.07,63.57),(111.74,63.57),(112.075,63.905),(112.075,64.575)])
route('GPIO12',6,lambda x,y,u,v:max(y,v)>81,[(97.4,81.1),(98.45,82.15),(105.98,82.15),(106.15,81.98),(120.77,81.98),(123.8,78.95)])
route('GPIO13',6,lambda x,y,u,v:max(y,v)>81,[(97.9,80.8),(98.96,81.86),(105.86,81.86),(106.03,81.69),(120.36,81.69),(122.9,79.15)])
route('EN_CORE',6,lambda x,y,u,v:max(y,v)>81.2,[(100.2,81),(100.77,81.57),(105.74,81.57),(105.91,81.4),(119.752,81.4),(120,81.152)])
route('ESP_EN',6,lambda x,y,u,v:min(x,u)>=97.55 and max(y,v)>82.3,[(97.55,82.3),(97.69,82.44),(106.162,82.44),(106.242,82.52)])
route('SDA',6,lambda x,y,u,v:min(x,u)>=103.65 and max(y,v)>81,[(103.65,81.3),(103.84,81.11),(115.59,81.11),(116.5,80.2)])
save(b)
