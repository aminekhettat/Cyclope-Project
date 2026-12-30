"""Banc F7 deux couches, KiCad 9. Géométrie en mm, grille du routeur 0,2 mm."""
import pcbnew as k, xml.etree.ElementTree as ET, numpy as np
from pathlib import Path
import csv,heapq,math,re,sys
board=k.BOARD()
def mm(x):return k.FromMM(float(x))
def pos(x,y):return k.VECTOR2I(mm(100+x),mm(80+y))
W,H=48,32
outline=k.PCB_SHAPE(board)
outline.SetLayer(k.Edge_Cuts)
outline.SetShape(k.SHAPE_T_RECT)
outline.SetStart(pos(0,0))
outline.SetEnd(pos(W,H))
outline.SetWidth(mm(.05))
board.Add(outline)
parts={r[0]:r for r in list(csv.reader(open('nomenclature.csv'),delimiter=';'))[1:]}
xy={'J1':(3,9),'U1':(19,15),'U2':(37,15),'U3':(15,25),'C5':(22,10.6),'C6':(40,10.6),'C10':(17,22.2),
'R1':(10,11),'C1':(10,13),'R8':(9,24),'R2':(23,24),'C2':(23,26),'D1':(26,21),'R3':(23,21),'D2':(27,25),'R4':(30,25),
'R5':(18,6),'C3':(22,6),'D3':(22,3),'R6':(18,3),'R10':(11,5),'R11':(11,7),'D4':(10,17),'R12':(10,19),
'C7':(14,3),'C8':(14,6),'C9':(14,9),'R7':(42,21),'R9':(38,23),'C4':(38,25)}
root=ET.parse('nets.xml')
nets={};nodes={};pads={};obstacles=[]
for net in root.findall('.//net'):
 name=net.get('name')
 nets[name]=k.NETINFO_ITEM(board,name)
 board.Add(nets[name]); pads[name]=[]
 for node in net.findall('node'):nodes[node.get('ref'),node.get('pin')]=name
uid=re.search(r'\(uuid "([^"]+)',Path('KiCad/Verrou.kicad_sch').read_text())[1]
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
 board.Add(fp)
 for pad in fp.Pads():
  name=nodes[ref,pad.GetNumber()]
  pad.SetNet(nets[name])
  x,y=k.ToMM(pad.GetPosition().x)-100,k.ToMM(pad.GetPosition().y)-80
  a,b=k.ToMM(pad.GetSize().x)/2,k.ToMM(pad.GetSize().y)/2
  pads[name].append((round(x*5),round(y*5),0))
  obstacles.append((name,x,y,a,b,2 if ref=='J1' else 0,'pad'))
def save():
 k.SaveBoard('KiCad/Verrou.kicad_pcb',board)
# Deux masques de dégagement pour chaque face et un pour les vias traversants.
nx,ny=W*5+1,H*5+1
dirs=[(1,0),(0,1),(-1,0),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)]
cache={}
def masks(net):
 out=np.zeros((nx,ny,3),bool)
 out[:5]=out[-5:]=out[:,:5]=out[:,-5:]=True
 start,out=cache.get(net,(0,out))
 for n,x,y,a,b,z,t in obstacles[start:]:
  if n==net and t in ('track','reserve'): continue
  i,j=max(0,int((x-a-1)*5)),max(0,int((y-b-1)*5))
  u,v=min(nx,int((x+a+1)*5+1)),min(ny,int((y+b+1)*5+1))
  d=np.maximum(abs(np.arange(i,u)[:,None]/5-x)-a,0)**2+np.maximum(abs(np.arange(j,v)/5-y)-b,0)**2
  r={'track':.08,'via':.25,'pad':0,'reserve':.25}[t]
  if n!=net:
   out[i:u,j:v,0 if z==2 else z:2 if z==2 else z+1]|=(d<(.259+r)**2)[:,:,None]
  out[i:u,j:v,2]|=d<(.43+r)**2
 cache[net]=(len(obstacles),out)
 return out
def search(start,goal,mask):
 gx,gy,gz=goal
 cost={start:0}; pred={start:None};queue=[(0,0,start)]
 while queue:
  _,c,p=heapq.heappop(queue)
  if c>cost[p]:continue
  if p==goal:
   path=[]
   while p!=None:path.append(p);p=pred[p]
   return path
  x,y,z=p
  for i,(dx,dy) in enumerate(dirs+[(0,0)]):
   q=(x+dx,y+dy,1-z if i==8 else z)
   if mask[q] or (i==8 and mask[x,y,2]):continue
   g=c+(280 if i==8 else 14 if i>3 else 10)
   if pred[p] and (x-dx,y-dy,z)!=pred[p]:g+=5
   if g>=cost.get(q,1e9):continue
   a,b=abs(q[0]-gx),abs(q[1]-gy)
   cost[q]=g;pred[q]=p
   heapq.heappush(queue,(g+10*max(a,b)+4*min(a,b)+(280 if q[2]!=gz else 0),g,q))
 raise ValueError((net,start,goal))
def loc(p):return pos(p[0]/5,p[1]/5)
def route(net,path):
 last=None
 for i,(p,q) in enumerate(zip(path,path[1:])):
  x,y,z=p
  d=tuple(b-a for a,b in zip(p,q))
  if d[2]:
   v=k.PCB_VIA(board);v.SetPosition(loc(p));v.SetWidth(mm(.5));v.SetDrill(mm(.3));v.SetLayerPair(k.F_Cu,k.B_Cu)
   v.SetNet(nets[net]);board.Add(v)
   obstacles.append((net,x/5,y/5,0,0,2,'via'))
  else:
   if last!=d:
    tr=k.PCB_TRACK(board);tr.SetStart(loc(p));tr.SetLayer([k.F_Cu,k.B_Cu][z]);tr.SetNet(nets[net]);tr.SetWidth(mm(.16));board.Add(tr)
   tr.SetEnd(loc(q))
   obstacles.append((net,x/5,y/5,0,0,z,'track'))
   obstacles.append((net,(x+q[0])/10,(y+q[1])/10,0,0,z,'track'))
  last=d
# Arbre couvrant, chemins courts d'abord.
pairs=[]
for net,plist in pads.items():
 done=plist[:1]; rest=plist[1:]
 while rest:
  l,a,b=min((math.dist(a,b),a,b) for a in done for b in rest)
  pairs.append((l,net,a,b));done.append(b);rest.remove(b)
for net,pl in pads.items():
 for p in pl:
  if p[0] in [81,109,171,199]:
   sign=-1 if p[0] in [81,171] else 1
   dist=8+(3 if p[1] in (68,75,82) else 0)
   for j in range(dist):obstacles.append((net,(p[0]+j*sign)/5,p[1]/5,0,0,0,"track"))
   obstacles.append((net,(p[0]+dist*sign)/5,p[1]/5,0,0,2,"reserve"))
linked={n:[] for n in nets}
for l,net,a,b in sorted(pairs,key=lambda p:(p[1] not in ('/PRESS','/RELEASE'),p)):
 tree=next((group for group in linked[net] if a in group),{a})
 target=min(sorted(tree),key=lambda p:math.dist(p,b)+15*p[2])
 path=search(target,b,masks(net))
 other=next((group for group in linked[net] if b in group),{b})
 linked[net]=[group for group in linked[net] if group is not tree and group is not other]+[tree|other|set(path)]
 route(net,path)
for layer in (k.F_Cu,k.B_Cu):
 z=k.ZONE(board);z.SetLayer(layer);z.SetNet(nets["/GND"])
 z.SetLocalClearance(mm(.2));z.SetMinThickness(mm(.2));z.SetPadConnection(k.ZONE_CONNECTION_FULL)
 contour=k.SHAPE_LINE_CHAIN()
 for x,y in [(.55,.55),(W-.55,.55),(W-.55,H-.55),(.55,H-.55)]:contour.Append(pos(x,y))
 contour.SetClosed(True);z.AddPolygon(contour);board.Add(z)
save()
board=k.LoadBoard(str(Path("KiCad/Verrou.kicad_pcb").resolve()))
board.BuildConnectivity();k.ZONE_FILLER(board).Fill(board.Zones())
save()
import json
pr=Path('KiCad/Verrou.kicad_pro')
cfg=json.loads(pr.read_text())
cfg['board']['design_settings']['rules'].update(min_clearance=.16,min_track_width=.16)
cfg['net_settings']['classes'][0].update(clearance=.16,track_width=.16,via_diameter=.5,via_drill=.3)
pr.write_text(json.dumps(cfg,indent=2)+'\n')
