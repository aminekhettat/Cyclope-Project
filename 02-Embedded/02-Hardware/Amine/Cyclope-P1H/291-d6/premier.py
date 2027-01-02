from base import *
b=build()
tracks=b.GetTracks()
removed=[];keep=[]
def drop(n,predicate):
 found=[t for t in tracks if t.GetNetname()==n and t.GetLayer()==2 and not isinstance(t,k.PCB_VIA) and predicate(*xy(t.GetStart()),*xy(t.GetEnd()))]
 print(n,len(found));assert found
 removed.extend(found)
def add(n,w,*points):
 for a,z in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(2);t.SetNet(b.FindNet(n));t.SetWidth(round(w*1e6))
  t.SetStart(pt(*a));t.SetEnd(pt(*z));b.Add(t);keep.append(t)
f=b.FindFootprintByReference('D6')
t=f.Reference();p=t.GetPosition();a=t.GetTextAngle()
f.SetOrientationDegrees(-90)
f.SetPosition(pt(112.58,64.19))
t.SetPosition(p);t.SetTextAngle(a)
assert xy(f.FindPadByNumber('1').GetPosition())==(112.58,63.84)
drop('PWRON',lambda x,y,u,v:u==112.45)
add('PWRON',.13,(112.58,63.84),(113.08,63.84),(113.44,64.2),(113.9,64.2))
drop('GND',lambda x,y,u,v:111.69<=x<=112.2 and y<65.49)
add('GND',.18,(112.58,64.54),(113.1,64.54),(113.87,65.31),(113.87,65.72),(113.9,65.75))
drop('CHGLED',lambda x,y,u,v:107.46<=x<=112.425)
add('CHGLED',.13,(107.46,63.475),(108.75,63.475),(108.845,63.57),(111.35,63.57),(111.8,64.02),(111.8,64.5),(112.225,64.925),(112.9,64.925))
drop('PWDN',lambda x,y,u,v:109.8<=x<=111.2 and y<=64.65)
add('PWDN',.13,(109.8,64.65),(110.594,63.856),(111.256,63.856),(111.35,63.95))
for t in tracks:
 if isinstance(t,k.PCB_VIA) and t.GetNetname()=='TS' and xy(t.GetPosition())==(110.9,64.25):t.SetPosition(pt(110.9,64.285))
for t in removed:b.Delete(t)
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H291')
b.BuildConnectivity();save(b)
