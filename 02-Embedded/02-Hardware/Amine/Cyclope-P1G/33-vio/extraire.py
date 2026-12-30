"""Extraction des deux faces avant ajout des signaux In3."""
import pcbnew as k,subprocess,json,sys,tempfile
from pathlib import Path
src=Path(sys.argv[1])/'Principal.kicad_pcb'
b=k.LoadBoard(str(src));b.BuildConnectivity();con=b.GetConnectivity()
with tempfile.TemporaryDirectory() as tmp:
 path=Path(tmp)/'d.json'
 subprocess.run(['kicad-cli','pcb','drc','--format','json','-o',str(path),str(src)],check=True,stdout=subprocess.DEVNULL)
 data=json.loads(path.read_text())
# Les vias en attente de remplissage sont recontrôlés sans filtre dans poser.py.
assert all(t["type"]=="via_dangling" for t in data["violations"]),data["violations"][:1]
def xy(p):return round(p.x/50000)-1580,round(p.y/50000)-1260
def net(p):return p.GetNetname().split('/')[-1] or '-'
def code(p):return p.m_Uuid.AsString()
def z(p):return int(p.IsOnLayer(k.B_Cu) and not p.IsOnLayer(k.F_Cu))
def bbox(p):
 bb=p.GetBoundingBox()
 return [bb.GetLeft()/50000-1580,bb.GetTop()/50000-1260,bb.GetRight()/50000-1580,bb.GetBottom()/50000-1260]
plane=['GND','V33','VIO'];nodes={};pads=[]
for f in b.GetFootprints():
 for pad in f.Pads():
  n=net(pad);u=code(pad);a=xy(pad.GetPosition());l=z(pad)
  thru=pad.GetAttribute() in (k.PAD_ATTRIB_PTH,k.PAD_ATTRIB_NPTH)
  print('O',n,2 if thru else l,*bbox(pad),int(thru))
  nodes[u]=(n,*a,l)
  if n in plane:
   ground=thru or bool(con.GetConnectedTracks(pad)) or any(x.GetAttribute()==k.PAD_ATTRIB_PTH for x in con.GetConnectedPads(pad))
   pads.append(('H' if ground else 'P',n,*a,l))
for t in b.GetTracks():
 n=net(t);x,y=xy(t.GetStart());u,v=xy(t.GetEnd());l=z(t)
 nodes[code(t)]=(n,x,y,l)
 if isinstance(t,k.PCB_VIA):print('V',n,x,y)
 else:print('T',n,l,x,y,u,v,t.GetWidth()/100000)
for p in sorted(pads):print(*p)
pairs=[]
for d in data['unconnected_items']:
 a,c=[nodes[q['uuid']] for q in d['items']]
 if a[0] in plane+["BAT"]:continue
 assert a[0]==c[0]
 pairs.append((a[0],*a[1:],*c[1:]))
for p in sorted(pairs):print('L',*p)
