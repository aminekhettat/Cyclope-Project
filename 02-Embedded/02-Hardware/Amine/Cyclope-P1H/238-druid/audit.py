"""Contrôle du cuivre réellement enregistré, des exclusions et des modifications."""
from profils import *
import sys,math
sys.path.insert(0,'../156-distribution')
from cuivre4 import k,xy,copper,sh,LineString,Point
from collections import defaultdict
def ecrire(n,h,rows):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(rows)
def signatures(n):
 j=json.loads(Path('test-reports',n,'Projet.json').read_text())
 return Counter((t['type'],t['description'],t['severity'],tuple(sorted(i['uuid'] for i in t['items']))) for t in j['violations'])
def read(b):
 pad={};via={};track={};parts={};edge=[]
 for f in b.GetFootprints():
  r=f.GetReference()
  parts[r]=(xy(f.GetPosition()),f.GetOrientationDegrees(),f.GetLayer(),f.GetFPIDAsString(),f.GetValue(),f.IsLocked())
  for p in f.Pads():pad[p.m_Uuid.AsString()]=(r,p.GetNumber(),p.GetNetname(),xy(p.GetPosition()))
 for t in b.GetTracks():
  n=t.GetNetname()
  if isinstance(t,k.PCB_VIA):via[n,xy(t.GetPosition()),t.GetDrill()]=t.GetWidth(k.F_Cu)
  else:track[t.m_Uuid.AsString()]=(n,t.GetLayer(),xy(t.GetStart()),xy(t.GetEnd()),t.GetWidth())
 for t in b.GetDrawings():
  if t.GetLayer()==k.Edge_Cuts:edge.append((xy(t.GetStart()),xy(t.GetEnd())))
 return parts,pad,via,track,sorted(edge)
base=read(k.LoadBoard(str(src/'Cyclope.kicad_pcb')))
out=[];diff=[];areas=[];returns=[]
for name in ['H227','A','B','C']:
 folder=src if name=='H227' else Path(name)
 for p in src.rglob('*'):
  if p.is_file() and p.suffix!='.kicad_pcb':assert digest(p)==digest(folder/p.relative_to(src))
 file=folder/'Cyclope.kicad_pcb'
 b=k.LoadBoard(str(file));part,pads,vias,tracks,edge=read(b)
 assert len(part)==166 and edge==base[4] and b.GetCopperLayerCount()==4 and b.GetDesignSettings().GetBoardThickness()==1000000
 assert set(vias)==set(base[2]) and len(vias)==318
 assert all(h==200000 for net,pos,h in vias)
 assert set(part)==set(base[0]) and set(pads)==set(base[1])
 changed={p for p in part if part[p]!=base[0][p]}
 assert changed==({'TP8'} if name=='C' else set())
 for uid,info in pads.items():
  assert info[:3]==base[1][uid][:3]
  if info[0] not in changed:assert info==base[1][uid]
 for key in set(tracks)&set(base[3]):assert tracks[key]==base[3][key]
 delta=set(tracks)^set(base[3])
 nets={(tracks.get(key) or base[3][key])[0] for key in delta}
 assert nets==({'BTN2'} if name=='C' else set() if name=='H227' else {'ARM_N','ESP_EN'})
 assert signatures(name)==signatures('H227')
 if name!='H227':
  assert not any(s['violations'] for s in json.loads(Path('test-reports',name,'erc.json').read_text())['sheets'])
 assert not any(l==k.In1_Cu for net,l,p,q,w in tracks.values())
 assert file.read_text().count('(keepout')==1
 zone=next(z for z in b.FindFootprintByReference('U4').Zones() if z.GetIsRuleArea())
 pts=zone.Outline().COutline(0)
 coords=[xy(pts.CPoint(i)) for i in range(pts.PointCount())]
 if name=='H227':excl=coords
 assert coords==excl
 box=sh.Polygon(coords)
 for n,p,h in vias:assert box.distance(Point(p))>=vias[n,p,h]/2e6
 for net,l,p,q,w in tracks.values():assert box.distance(LineString([p,q]))>=w/2e6
 channels={}
 for net in ('GND','V33','BAT','VSYS','DOVDD','DVDD','AVDD','AL1','AL2','USB5','VBUS','LX1','LX2'):
  sheets,holes,_=copper(b,net)
  if net=='GND':plane=sheets[1]
  assert all(s.intersection(box).area<1e-6 for s in sheets)
  areas.append([name,net,*[round(s.area,6) for s in sheets]])
  channels[net]=[sh.normalize(s).wkb for s in sheets]
 if name=='H227':original=channels
 altered=[net for net in channels if channels[net]!=original[net]]
 if name=='C':assert not altered
 for net in ('USB_DP','USB_DM','MCLK','A_PCLK','FB','ARM_N','ESP_EN','BTN2'):
  lines=[LineString([p,q]) for n,l,p,q,w in tracks.values() if n==net]
  returns.append([name,net,sum(x.length for x in lines),sum(x.difference(plane).length for x in lines),sum(1 for n,p,d in vias if n==net)])
 counts=Counter(vias.values())
 for (net,p,h),w in sorted(vias.items()):
  if w!=400000:diff.append([name,net,*p,w/1e6,(w-h)/2e6])
 row=[name,counts[400000],counts[450000],counts[500000],sum(w<450000 for w in vias.values()),sum(w<500000 for w in vias.values()),round(plane.area,5),len(sh.get_parts(plane)),' '.join(altered),' '.join(sorted(nets))]
 print(row,coords,flush=True);out.append(row)
ecrire('Audit','Carte D040 D045 D050 Sous0125 Sous015 GND_In1_mm2 Parties_In1 Cuivres_modifies Pistes_modifiees',out)
ecrire('Surfaces','Carte Net F_mm2 In1_mm2 In2_mm2 B_mm2',areas)
ecrire('Retours','Carte Net Longueur_mm Projection_hors_GND_mm Vias',returns)
ecrire('Anneaux','Carte Net X Y Diametre_mm Anneau_mm',diff)
