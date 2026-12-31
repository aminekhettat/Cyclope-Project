"""Carte de caractérisation du départ SYS, deux couches, unités en mm."""
import pcbnew as k, xml.etree.ElementTree as ET, numpy as np
from pathlib import Path
import csv,heapq,math,re,sys
board=k.BOARD()
def mm(x):return k.FromMM(float(x))
def pos(x,y):return k.VECTOR2I(mm(100+x),mm(80+y))
W,H=32.4,22
outline=k.PCB_SHAPE(board)
outline.SetLayer(k.Edge_Cuts)
outline.SetShape(k.SHAPE_T_RECT)
outline.SetStart(pos(0,0))
outline.SetEnd(pos(W,H))
outline.SetWidth(mm(.05))
board.Add(outline)
parts={r[0]:r for r in list(csv.reader(open('nomenclature.csv'),delimiter=';'))[1:]}
xy={'U1':(16,9.75),'U2':(6,8),'C1':(20.3,9.25),'C2':(3.2,7.35),'C3':(19.25,16.2),
    'R1':(10,9.5),'R2':(12.15,10.26),'R3':(19.28,14.55),'R4':(16,14.55),'R5':(12.8,14.55),'R6':(3.5,11.5),
    'J1':(2.5,4),'J2':(23.5,4),'J3':(10,18.5),'J4':(16,19),'J5':(3,18.5),'J6':(10,3)}
for r in ['U1','C1','R2','C3','R3','R4','R5','J2','J4']:xy[r]=(xy[r][0]+4,xy[r][1])
xy.update(R7=(12.4,6.15),R8=(12.4,11.3),C4=(14.45,6.8),C5=(14.45,10.25))
for r in list(xy):
 if xy[r][0]>=14.4:xy[r]=(xy[r][0]+2.4,xy[r][1])
xy.update(C6=(14.45,6.8),C7=(14.45,10.25))
xy.update(R9=(25.64,12.35),J7=(29.8,13.5))
root=ET.parse('nets.xml')
nets={};nodes={};pads={};obstacles=[]
for net in root.findall('.//net'):
 name=net.get('name')
 nets[name]=k.NETINFO_ITEM(board,name)
 board.Add(nets[name]); pads[name]=[]
 for node in net.findall('node'):nodes[node.get('ref'),node.get('pin')]=name
uid=re.search(r'\(uuid "([^"]+)',Path('KiCad/Depart.kicad_sch').read_text())[1]
for comp in root.findall('.//comp'):
 ref=comp.get('ref')
 _,val,mpn,code,foot,conn=parts[ref]
 lib,model=foot.split(':')
 fp=k.FootprintLoad('/usr/share/kicad/footprints/'+lib+'.pretty',model)
 fp.SetFPID(k.LIB_ID(lib,model))
 fp.SetPosition(pos(*xy[ref]));fp.SetReference(ref);fp.SetValue(val)
 path=k.KIID_PATH()
 for id in (uid,comp.findtext('tstamps')):path.push_back(k.KIID(id))
 fp.SetPath(path)
 fp.Reference().SetLayer(k.F_Fab)
 fp.Reference().SetTextSize(k.VECTOR2I(mm(.7),mm(.7)))
 fp.Reference().SetPosition(fp.GetPosition())
 fp.Value().SetVisible(False)
 fp.SetOrientationDegrees({"C4":-90,"C5":-90,"C6":-90,"C7":-90,"R1":-90,"R2":-90,"R9":180,"R3":180,"R4":180,"R5":180,"R6":180,"C2":180}.get(ref,0))
 board.Add(fp)
 for pad in fp.Pads():
  if not pad.GetNumber():continue
  name=nodes[ref,pad.GetNumber()]
  pad.SetNet(nets[name])
  x,y=k.ToMM(pad.GetPosition().x)-100,k.ToMM(pad.GetPosition().y)-80
  a,b=k.ToMM(pad.GetSize().x)/2,k.ToMM(pad.GetSize().y)/2
  pads[name].append((round(x*5),round(y*5),0))
  obstacles.append((name,x,y,a,b,2 if ref=='J1' else 0,'pad'))
def save():
 k.SaveBoard('KiCad/Depart.kicad_pcb',board)

def track(n,w,*points,l=k.F_Cu):
 for a,b in zip(points,points[1:]):
  t=k.PCB_TRACK(board);t.SetNet(nets['/'+n]);t.SetStart(pos(*a));t.SetEnd(pos(*b));t.SetWidth(mm(w));t.SetLayer(l);board.Add(t)
def via(x,y,n="GND"):
 v=k.PCB_VIA(board);v.SetPosition(pos(x,y));v.SetWidth(mm(.6));v.SetDrill(mm(.3));v.SetNet(nets['/'+n]);v.SetLayerPair(k.F_Cu,k.B_Cu);board.Add(v)
exec(Path('routes.py').read_text())
for x,y,s in [(22.4,2.1,'P1G 102'),(2.5,2,'SYS'),(29.9,2,'GND'),(10,5,'MES'),(3,20.45,'ON'),(10,20.45,'SYS_V'),(22.4,20.85,'ALERTE'),(29.8,15.5,'RAZ')]:
 t=k.PCB_TEXT(board);t.SetLayer(k.F_SilkS);t.SetText(s);t.SetPosition(pos(x,y));t.SetTextSize(k.VECTOR2I(mm(.85),mm(.85)));t.SetTextThickness(mm(.15));board.Add(t)
for layer in (k.F_Cu,k.B_Cu):
 z=k.ZONE(board);z.SetLayer(layer);z.SetNet(nets["/GND"])
 z.SetLocalClearance(mm(.2));z.SetMinThickness(mm(.2));z.SetPadConnection(k.ZONE_CONNECTION_FULL)
 contour=k.SHAPE_LINE_CHAIN()
 for x,y in [(.55,.55),(W-.55,.55),(W-.55,H-.55),(.55,H-.55)]:contour.Append(pos(x,y))
 contour.SetClosed(True);z.AddPolygon(contour);board.Add(z)
save()
board=k.LoadBoard(str(Path("KiCad/Depart.kicad_pcb").resolve()))
board.BuildConnectivity();k.ZONE_FILLER(board).Fill(board.Zones())
save()
import json
pr=Path('KiCad/Depart.kicad_pro')
cfg=json.loads(pr.read_text())
cfg['board']['design_settings']['rules'].update(min_clearance=.15,min_track_width=.15)
cfg['net_settings']['classes'][0].update(clearance=.15,track_width=.15,via_diameter=.6,via_drill=.3)
pr.write_text(json.dumps(cfg,indent=2)+'\n')
