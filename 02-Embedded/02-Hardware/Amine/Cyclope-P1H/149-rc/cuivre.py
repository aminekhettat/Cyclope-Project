import pcbnew as k
from collections import Counter
file='KiCad/Cyclope.kicad_pcb'
b=k.LoadBoard(file)
for o in list(b.GetTracks())+list(b.Zones()):
 b.Remove(o);o.thisown=False
def pt(x,y):return k.VECTOR2I_MM(76.5+x*.05,63+y*.05)
count=Counter()
for line in open('pistes.txt'):
 op,n,*args=line.split()
 if op=='#':continue
 count[op]+=1
 if op=='V':
  t=k.PCB_VIA(b);t.SetPosition(pt(*map(float,args)));t.SetDrill(200000);t.SetWidth(400000);t.SetLayerPair(k.F_Cu,k.B_Cu)
 else:
  h,x,y,u,v,w=map(float,args);h=int(h);w=int(w)
  t=k.PCB_TRACK(b);t.SetStart(pt(x,y));t.SetEnd(pt(u,v));t.SetLayer([k.F_Cu,k.B_Cu,k.In2_Cu,k.In1_Cu][h]);t.SetWidth(w*1000)
 t.SetNet(b.FindNet(n));b.Add(t)
for layer,n in [(k.In1_Cu,'GND'),(k.In2_Cu,'V33')]:
 z=k.ZONE(b);z.SetLayer(layer);z.SetNet(b.FindNet(n));z.SetLocalClearance(150000);z.SetMinThickness(130000);z.SetPadConnection(k.ZONE_CONNECTION_FULL)
 poly=z.Outline();poly.NewOutline()
 for x,y in [(0,0),(1030,0),(1030,391),(610,391),(610,409),(0,409)]:
  p=pt(x,y);poly.Append(p.x,p.y)
 b.Add(z)
b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones());k.SaveBoard(file,b)
print(count)
