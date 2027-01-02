from base import *
b=k.LoadBoard(str(dest/'Cyclope.kicad_pcb'))
links=[]
v=next(t for t in b.GetTracks() if isinstance(t,k.PCB_VIA) and t.GetNetname()=='V33' and abs(xy(t.GetPosition())[0]-100)<.1 and abs(xy(t.GetPosition())[1]-79)<.1)
p=xy(v.GetPosition())
q=next(xy(t.GetStart()) for t in b.GetTracks() if t.GetNetname()=='V33' and t.GetLayer()==6 and abs(xy(t.GetStart())[0]-103.65)<.01 and abs(xy(t.GetStart())[1]-78.9)<.01)
for a,c in [(p,(p[0]+abs(q[1]-p[1]),q[1])),((p[0]+abs(q[1]-p[1]),q[1]),q)]:
 t=k.PCB_TRACK(b);t.SetLayer(6);t.SetNet(b.FindNet('V33'));t.SetWidth(200000)
 t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t);links.append(t)
b.BuildConnectivity();save(b)
