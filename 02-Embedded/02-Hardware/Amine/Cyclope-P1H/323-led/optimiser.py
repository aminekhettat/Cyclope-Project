from base import *
b=build();tracks=list(b.GetTracks());removed=[];keep=[]
def add(n,l,width,*points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(l);t.SetNet(b.FindNet(n));t.SetWidth(round(width*1e6))
  t.SetStart(pt(*a));t.SetEnd(pt(*c));b.Add(t);keep.append(t)
vias={'CHGLED':(108.86,63.70402,108.878,63.727),'PWDN':(109.124981,64.86816,109.135,64.921)}
maps={
 ('AL2',2):{(108.588708,65.049268):(108.633,65.049268),(108.93532,65.39588):(108.93532,65.48)},
 ('CHGLED',2):{(108.86,63.70402):(108.878,63.727),(108.99,63.57402):(109.03098,63.57402)},
 ('CHGLED',6):{(108.86,63.70402):(108.878,63.727),(108.721,63.56502):(108.71602,63.56502)},
 ('PWDN',2):{(109.124981,64.86816):(109.135,64.921),(109.696671,64.86816):(109.643831,64.921)},
 ('PWDN',6):{(109.124981,64.86816):(109.135,64.921),(109.071641,64.81482):(109.02882,64.81482)},
 ('IRQ',0):{(108.94,64.23):(109.016,64.23),(109.57,63.6):(109.531,63.6)},
 ('VRTC',6):{(108.39,63.849001):(108.33,63.849001),(108.664119,64.12312):(108.650999,64.17),(109.08,64.12312):(109.093,64.17),(109.63812,63.565):(109.698,63.565)},
 ('DOVDD',6):{(108.255,64.15):(108.21,64.15),(108.50814,64.40314):(108.513,64.453),(109.44186,64.40314):(109.38,64.453),(109.645,64.2):(109.633,64.2)}}
for t in tracks:
 n=t.GetNetname()
 if isinstance(t,k.PCB_VIA):
  if n in vias and xy(t.GetPosition())==vias[n][:2]:
   t.SetPosition(pt(*vias[n][2:]));print(n)
   if n=='CHGLED':t.SetWidth(450000)
  continue
 if n=='AL2' and t.GetLayer()==2 and xy(t.GetStart())==(108.588708,65.049268) and xy(t.GetEnd())==(108.93532,65.39588):
  t.SetStart(pt(108.633,65.049268));t.SetEnd(pt(108.831,65.37568))
  add(n,2,.18,(108.831,65.37568),(108.93532,65.48));continue
 if n=='IRQ' and t.GetLayer()==0 and xy(t.GetStart())==(108.94,64.23):
  t.SetStart(pt(109.016,64.23));t.SetEnd(pt(109.321,63.925))
  add(n,0,.13,(109.321,63.925),(109.321,63.81),(109.531,63.6));continue
 changes=maps.get((n,t.GetLayer()),{})
 for a,write in [(xy(t.GetStart()),t.SetStart),(xy(t.GetEnd()),t.SetEnd)]:
  if a in changes:write(pt(*changes[a]))
for t in b.GetDrawings():
 if t.GetClass()=='PCB_TEXT' and t.GetText().startswith('CYCLOPE'):t.SetText('CYCLOPE H323')
b.BuildConnectivity();save(b)
