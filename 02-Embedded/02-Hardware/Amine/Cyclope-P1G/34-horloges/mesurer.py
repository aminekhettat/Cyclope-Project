"""Chemins lus dans le cuivre exporté, avec transitions et test des plages."""
from pathlib import Path
import math,csv,heapq,re,collections,pcbnew as k
from shapely import box,Point
def save(p,rows):
 with open(p+'.csv','w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
def xy(p):return (p.x/1e6,p.y/1e6)
def net(t):return t.GetNetname().split('/')[-1]
rows=[];details=[];allnets=[]
for name in ['initial','court','double']:
 b=k.LoadBoard('KiCad/'+name+'/Principal.kicad_pcb')
 tracks=list(b.GetTracks())
 F={f.GetReference():f for f in b.GetFootprints()}
 report=Path(name+'-drc.rpt').read_text()
 errors,missing,parity=map(int,re.findall(r'Found (\d+)',report))
 assert errors==parity==0
 pads=[]
 for f in F.values():
  for p in f.Pads():
   if not p.GetNumber():continue
   rect=p.GetBoundingBox()
   pads.append((box(*xy(rect.GetOrigin()),*xy(rect.GetEnd())),f.GetReference()+'.'+p.GetNumber()))
 for t in tracks:
  if not isinstance(t,k.PCB_VIA):continue
  x,y=xy(t.GetPosition())
  gap,ref=min((p.distance(Point(x,y))-t.GetDrillValue()/2e6,r) for p,r in pads)
  details.append(dict(profil=name,signal=net(t),x=x,y=y,voisin=ref,jeu_mm=round(gap,4)))
 # Grouper les connexions manquantes et l'ensemble des branches.
 unconnected=collections.Counter()
 for block in report.split('[unconnected_items]')[1:]:
  n=re.search(r'\[([^]]+)\]',block)[1].split('/')[-1]
  unconnected[n]+=1
 for n in sorted(set(net(t) for t in tracks)|set(unconnected)):
  group=[t for t in tracks if net(t)==n]
  allnets.append(dict(profil=name,signal=n,liaisons_manquantes=unconnected[n],vias=sum(isinstance(t,k.PCB_VIA) for t in group),longueur_totale_mm=round(sum(t.GetLength()/1e6 for t in group if not isinstance(t,k.PCB_VIA)),4)))
 print(name,missing,len(tracks),sum(isinstance(t,k.PCB_VIA) for t in tracks),min(r['jeu_mm'] for r in details if r['profil']==name))
 chemins=[("AVDD","U203.5","J2.4"),("PCLK","U302.2","U4.12"),("CPCLK","J2.17","U302.20")]
 for n,s,t,r in [("CMCLK","U302.16","J2.13","R312.1"),("MCLK_ESP","U4.19","U302.6","R311.1")]:
  chemins.extend([(n,s,t),(n,s,r),(n,t,r)])
 for n,source,target in chemins:
  graph=collections.defaultdict(list)
  for t in tracks:
   if net(t)!=n:continue
   if isinstance(t,k.PCB_VIA):
    a=(*xy(t.GetPosition()),0);c=(*xy(t.GetPosition()),1);l=0;v=1;r=0
   else:
    layer=int(t.GetLayer()==k.B_Cu)
    a=(*xy(t.GetStart()),layer);c=(*xy(t.GetEnd()),layer)
    l=t.GetLength()/1e6;v=0;r=17.24*l/(35*t.GetWidth()/1e6)
   graph[a].append((c,l,v,r));graph[c].append((a,l,v,r))
  def ends(key):
   f,num=key.split('.');p=F[f].FindPadByNumber(num)
   assert net(p)==n
   return [node for node in graph if node[2]==int(F[f].IsFlipped()) and p.HitTest(k.VECTOR2I_MM(*node[:2]))]
  start=ends(source);finish=ends(target)
  # Point de raccordement le plus proche du centre nominal, sur la grille.
  def center(key,nodes):
   r,i=key.split('.');p=xy(F[r].FindPadByNumber(i).GetPosition())
   return min(nodes,key=lambda q:math.dist(q[:2],p))
  first=center(source,start);last=center(target,finish)
  queue=[(0.,0,0.,first)];done=set()
  while queue:
   d,vias,r,p=heapq.heappop(queue)
   if p in done:continue
   done.add(p)
   if p==last:break
   for q,l,v,delta in graph[p]:heapq.heappush(queue,(d+l,vias+v,r+delta,q))
  else:raise ValueError((n,source,target,start,finish))
  rows.append(dict(profil=name,signal=n,de=source,vers=target,longueur_mm=round(d,5),vias=vias,mOhm_35um=round(r,4)))
  print(source,round(d,2),vias,round(r,2))
save('chemins',rows);save('vias',details);save('reseaux',allnets)
assert min(x['jeu_mm'] for x in details)>=.15
