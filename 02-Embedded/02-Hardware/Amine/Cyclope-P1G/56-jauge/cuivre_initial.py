"""Coupon de mesure BQ27421, deux couches, KiCad 9, en mm."""
import pcbnew as k, xml.etree.ElementTree as ET, numpy as np
from pathlib import Path
import csv,heapq,math,re,sys
board=k.BOARD()
def mm(x):return k.FromMM(float(x))
def pos(x,y):return k.VECTOR2I(mm(100+x),mm(80+y))
W,H=24,18
outline=k.PCB_SHAPE(board)
outline.SetLayer(k.Edge_Cuts)
outline.SetShape(k.SHAPE_T_RECT)
outline.SetStart(pos(0,0))
outline.SetEnd(pos(W,H))
outline.SetWidth(mm(.05))
board.Add(outline)
parts={r[0]:r for r in list(csv.reader(open('nomenclature.csv'),delimiter=';'))[1:]}

xy={'U1':(12,9),'C1':(15.35,10.65),'C2':(15.35,9),'R1':(8.9,7.5),'R2':(8.9,9),'R3':(9.6,5),'R4':(14.4,5),
    'J1':(21,12.5),'J2':(3,12.5),'J3':(12,15.25),'J4':(7,2.4),'J5':(17,2.4)}
root=ET.parse('nets.xml')
nets={};nodes={};pads={};obstacles=[]
for net in root.findall('.//net'):
 name=net.get('name')
 nets[name]=k.NETINFO_ITEM(board,name)
 board.Add(nets[name]); pads[name]=[]
 for node in net.findall('node'):nodes[node.get('ref'),node.get('pin')]=name
uid=re.search(r'\(uuid "([^"]+)',Path('KiCad/Jauge.kicad_sch').read_text())[1]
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
 if ref in ("R1","R2","R3"):fp.SetOrientationDegrees(180)
 board.Add(fp)
 for pad in fp.Pads():
  name=nodes[ref,pad.GetNumber()]
  pad.SetNet(nets[name])
  x,y=k.ToMM(pad.GetPosition().x)-100,k.ToMM(pad.GetPosition().y)-80
  a,b=k.ToMM(pad.GetSize().x)/2,k.ToMM(pad.GetSize().y)/2
  pads[name].append((round(x*5),round(y*5),0))
  obstacles.append((name,x,y,a,b,2 if ref=='J1' else 0,'pad'))
def save():
 k.SaveBoard('KiCad/Jauge.kicad_pcb',board)

def track(n,w,*points,l=k.F_Cu):
 for a,b in zip(points,points[1:]):
  t=k.PCB_TRACK(board);t.SetNet(nets['/'+n]);t.SetStart(pos(*a));t.SetEnd(pos(*b));t.SetWidth(mm(w));t.SetLayer(l);board.Add(t)
def via(x,y,n="GND"):
 v=k.PCB_VIA(board);v.SetPosition(pos(x,y));v.SetWidth(mm(.6));v.SetDrill(mm(.3));v.SetNet(nets['/'+n]);v.SetLayerPair(k.F_Cu,k.B_Cu);board.Add(v)
track('GND',.15,(12,9),(11.5,9.5),(11.3,9.7),(10.7,9.7))
via(10.7,9.7)
track('BIN',.15,(11.5,9),(9.41,9))
track('GP',.15,(11.5,8.5),(10.41,8.5),(9.41,7.5))
track('VDD',.15,(12.5,9),(14.575,9))
track('VDD',.15,(14.575,9),(14.575,7.85))
via(14.575,7.85,'VDD')
track('VDD',.15,(8.39,7.5),(7.55,7.5))
via(7.55,7.5,'VDD')
track('VDD',.15,(7.55,7.5),(14.225,7.5),(14.575,7.85),l=k.B_Cu)
track('SDA',.15,(12,8.5),(12,6.89),(10.11,5),(10.11,4.4),(8.11,2.4),(7,2.4))
track('SCL',.15,(12.5,8.5),(12.5,6.39),(13.89,5),(13.89,4.4),(15.89,2.4),(17,2.4))
track('SRX',.2,(12,9.5),(12,10.25))
track('SRX',.5,(12,10.25),(11.25,11))
track('SRX',1.25,(11.25,11),(9.75,12.5),(3,12.5))
track('PACK',.2,(12.5,9.5),(12.9,9.9))
track('PACK',.45,(12.9,9.9),(14.575,10.425),(14.575,10.65))
track('PACK',.65,(14.575,10.65),(14.575,11.65))
track('PACK',1.25,(14.575,11.65),(15.425,12.5),(21,12.5))
for x,y in [(17.1,9),(17.1,10.65),(7.5,9),(8.2,5),(15.8,5),(10,15.25),(14,15.25),(4,6),(20,6),(4,15.5),(20,15.5)]:via(x,y)
for x,y,s in [(12,1.8,"P1G 56"),(3,10.3,"SRX"),(21,10.3,"PACK"),(12,13.3,"GND"),(4,2.4,"SDA"),(20,2.4,"SCL"),(12,4,"0x55")]:
 t=k.PCB_TEXT(board);t.SetLayer(k.F_SilkS);t.SetText(s);t.SetPosition(pos(x,y));t.SetTextSize(k.VECTOR2I(mm(.85),mm(.85)));t.SetTextThickness(mm(.15));board.Add(t)
for layer in (k.F_Cu,k.B_Cu):
 z=k.ZONE(board);z.SetLayer(layer);z.SetNet(nets["/GND"])
 z.SetLocalClearance(mm(.2));z.SetMinThickness(mm(.2));z.SetPadConnection(k.ZONE_CONNECTION_FULL)
 contour=k.SHAPE_LINE_CHAIN()
 for x,y in [(.55,.55),(W-.55,.55),(W-.55,H-.55),(.55,H-.55)]:contour.Append(pos(x,y))
 contour.SetClosed(True);z.AddPolygon(contour);board.Add(z)
save()
board=k.LoadBoard(str(Path("KiCad/Jauge.kicad_pcb").resolve()))
board.BuildConnectivity();k.ZONE_FILLER(board).Fill(board.Zones())
save()
import json
pr=Path('KiCad/Jauge.kicad_pro')
cfg=json.loads(pr.read_text())
cfg['board']['design_settings']['rules'].update(min_clearance=.15,min_track_width=.15)
cfg['net_settings']['classes'][0].update(clearance=.15,track_width=.15,via_diameter=.6,via_drill=.3)
pr.write_text(json.dumps(cfg,indent=2)+'\n')
