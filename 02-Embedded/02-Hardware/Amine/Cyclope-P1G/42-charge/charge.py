"""Simplifier ISET et TMR. Conserver les identifiants des deux composants maintenus."""
def simplifier(folder,b,k):
 import re
 def ref(n):return b.FindFootprintByReference(n)
 def pt(t):return tuple(round((i-o)*20) for i,o in zip(k.ToMM(t.GetStart()),(79,63)))
 tab={'R104':('2k2','3k3','0402WGF2201TCE','0402WGF3301TCE','C25879','C25890'),'R106':('47k','68k','0402WGF4702TCE','0402WGF6802TCE','C25792','C36871')}
 for p in (folder/'F02.kicad_sch',folder/'GEN3.kicad_sym'):
  lines=p.read_text().splitlines()
  for j,l in enumerate(lines):
   for r,vals in tab.items():
    if '"GEN3:'+r+'"' in l or l.startswith('(symbol "'+r+'"'):
     for a,c in zip(vals[::2],vals[1::2]):l=l.replace('"'+a+'"','"'+c+'"')
     lines[j]=l
   if p.suffix=='.kicad_sch':
    if l.startswith('(symbol(lib_id "GEN3:') and any('GEN3:'+r+'"' in l for r in ['R105','R107','R108']):
     lines[j-4:j+1]=['']*5
    if l.startswith('(label "SET2"(at 59.69') or l.startswith('(label "T1"(at 219.71'):
     lines[j]=re.sub(r'^\(label "[^"]+"','(global_label "GND"(shape bidirectional)',l)
  p.write_text('\n'.join(lines))
 ref('R104').SetPosition(ref('R107').GetPosition())
 for n,vals in tab.items():
  f=ref(n);f.SetValue(vals[1]);f.FindPadByNumber('2').SetNet(b.FindNet('GND'))
  for field in f.GetFields():
   if field.GetName() in ('MPN','LCSC'):field.SetText(vals[3 if field.GetName()=='MPN' else 5])
 for n in ['R105','R107','R108']:b.Delete(ref(n))
 iset=ref('R104').FindPadByNumber('1').GetNet()
 for t in list(b.GetTracks()):
  n=t.GetNetname().split('/')[-1]
  if n=='T1' and (isinstance(t,k.PCB_VIA) or t.GetLayer()==k.In2_Cu):t.SetNet(iset)
  elif n in ('T1','T2','SET2') or (n=='GND' and pt(t) in ((771,17),(592,226),(592,239))):b.Delete(t)
 def tr(net,w,*points):
  for (x,y),(u,v) in zip(points,points[1:]):
   assert x==u or y==v or abs(abs(x-u)-abs(y-v))<1e-6
   t=k.PCB_TRACK(b);t.SetLayer(k.F_Cu);t.SetNet(net);t.SetWidth(w*1000)
   t.SetStart(k.VECTOR2I_MM(79+x*.05,63+y*.05));t.SetEnd(k.VECTOR2I_MM(79+u*.05,63+v*.05));b.Add(t)
 tr(iset,100,(721,111),(728,111),(733,106))
 tr(b.FindNet('GND'),180,(753,30),(766,17),(783,17))
 tr(b.FindNet('GND'),180,(716,173),(719,170),(719,144))
 r=ref('R119');r.SetPosition(k.VECTOR2I_MM(115,64.36))
 for t in list(b.GetTracks()):
  n=t.GetNetname().split('/')[-1]
  if n=='GND' and pt(t)==(728,16):
   t.SetPosition(k.VECTOR2I_MM(115,63.85));t.SetWidth(300000);t.SetDrill(150000)
  elif n=='GND' and pt(t) in ((716,17),(727,17)):b.Delete(t)
  elif n=='RET' and pt(t)==(729,24):t.SetEnd(k.VECTOR2I_MM(115,64.65))
 for t in list(b.GetTracks()):
  n=t.GetNetname().split('/')[-1]
  if n=='RET' and t.GetLayer()==k.In5_Cu:b.Delete(t)
  elif n=='UART_TX' and t.GetLayer()==k.In5_Cu and 594<=pt(t)[0]<=676:b.Delete(t)
 def inner(name,*pts):
  for (x,y),(u,v) in zip(pts,pts[1:]):
   assert x==u or y==v or abs(abs(x-u)-abs(y-v))<1e-6
   t=k.PCB_TRACK(b);t.SetLayer(k.In5_Cu);t.SetNet(next(item.GetNet() for item in b.GetTracks() if item.GetNetname().split('/')[-1]==name));t.SetWidth(100000)
   t.SetStart(k.VECTOR2I_MM(79+x*.05,63+y*.05));t.SetEnd(k.VECTOR2I_MM(79+u*.05,63+v*.05));b.Add(t)
 inner('RET',(583,134),(648,69),(663,69),(671,61),(758,61))
 inner('UART_TX',(594,64),(638,64),(670,32),(725,32))
 for x,y in [(657,58),(528,124.5)]:
  v=k.PCB_VIA(b);v.SetNet(b.FindNet('CHG_N'));v.SetLayerPair(k.F_Cu,k.B_Cu);v.SetPosition(k.VECTOR2I_MM(79+x*.05,63+y*.05));v.SetWidth(300000);v.SetDrill(150000);b.Add(v)
 for t in list(b.GetTracks()):
  n=t.GetNetname().split('/')[-1]
  if n=='GND' and t.GetLayer()==k.B_Cu and pt(t) in [(644,56),(636,56)]:b.Delete(t)
  if n=='CE_N' and t.GetLayer()==k.In5_Cu and pt(t) in [(699,120),(672,120),(637,155)]:b.Delete(t)
 def face2(name,*pts):
  for (x,y),(u,v) in zip(pts,pts[1:]):
   assert x==u or y==v or abs(abs(x-u)-abs(y-v))<1e-6
   t=k.PCB_TRACK(b);t.SetLayer(k.B_Cu);t.SetNet(b.FindNet(name));t.SetWidth(180000)
   t.SetStart(k.VECTOR2I_MM(79+x*.05,63+y*.05));t.SetEnd(k.VECTOR2I_MM(79+u*.05,63+v*.05));b.Add(t)
 face2('GND',(644,56),(644,53),(639,48),(628,48),(627,47))
 inner('CE_N',(699,120),(681,120),(646,155),(633,155))
 ilim=ref('R103').FindPadByNumber('1').GetNet()
 for x,y in [(632,57),(660.25,125)]:
  v=k.PCB_VIA(b);v.SetNet(ilim);v.SetLayerPair(k.F_Cu,k.B_Cu);v.SetPosition(k.VECTOR2I_MM(79+x*.05,63+y*.05));v.SetWidth(300000);v.SetDrill(150000);b.Add(v)
 tr(ilim,100,(677,97),(670,97),(660.25,106.75),(660.25,125))
 ref('D4').SetPosition(ref('D4').GetPosition()+k.VECTOR2I_MM(0,.05))
