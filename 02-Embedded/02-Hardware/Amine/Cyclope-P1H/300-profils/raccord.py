from base import *
b=k.LoadBoard(str(dest/'Cyclope.kicad_pcb'))
links=[]
for t in list(b.GetTracks()):
 if t.GetNetname()=='V33' and t.GetLayer()==6 and t.GetWidth() in (150000,200000) and 99.71<=xy(t.GetStart())[0]<100.2 and abs(xy(t.GetStart())[1]-79)<.35:b.Delete(t)
for t in b.GetTracks():
 if not isinstance(t,k.PCB_VIA):continue
 x,y=xy(t.GetPosition())
 if t.GetNetname()=='SIO_C' and abs(y-79.6)<.2:t.SetPosition(pt(99.236,79.536))
 if t.GetNetname()=='V33' and abs(x-100)<.1 and abs(y-79)<.1:p=(x,y)
 if t.GetNetname()=='SDA' and abs(x-98.67)<.1 and abs(y-79.25)<.15:t.SetPosition(pt(98.673668,79.247164))
points=[p,(99.714,p[1]+p[0]-99.714),(99.714,80.35)]
for a,c in zip(points,points[1:]):
 t=k.PCB_TRACK(b);t.SetLayer(6);t.SetNet(b.FindNet('V33'));t.SetWidth(150000)
 t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t);links.append(t)
b.BuildConnectivity();save(b)
