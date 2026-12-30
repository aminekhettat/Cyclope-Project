"""Chemins lus dans le cuivre exporté, avec transitions et test des plages."""
from pathlib import Path
import math,csv,heapq,re,collections,pcbnew as k
from shapely import box,Point
from bilan import bilan
def save(p,rows):
 with open(p+'.csv','w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
def xy(p):return (p.x/1e6,p.y/1e6)
def net(t):return t.GetNetname().split('/')[-1]
rows=[];details=[];allnets=[]
for name in ['base','fin']:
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
 for n,source,target in [('USB_DP','J1.A6','R19.1'),('USB_DP','J1.B6','R19.1'),('USB_DM','J1.A7','R20.1'),('USB_DM','J1.B7','R20.1'),('DP','R19.2','U4.14'),('DM','R20.2','U4.13'),('BAT','J3.1','U101.2')]:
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
def pair(key,col='longueur_mm'):
 a,b=[next(x[col] for x in rows if x['profil']==n and x['de']==key) for n in ('base','fin')]
 return f'if(rev,{b},{a})'
s=Path('../16-paire/paire.cir').read_text()
s='P1G F9 USB estimated transit for two four-layer placements\n'+s[s.index('.step'):s.index('.param lp')]+f""".param lp={{if(sens,{pair('J1.B6')},{pair('J1.A6')})}}
.param lm={{if(sens,{pair('J1.B7')},{pair('J1.A7')})}}
.param ap={{{pair('R19.2')}}} am={{{pair('R20.2')}}}
"""+s[s.index('Vp sp'):]
s=s.replace('4*cv+.5p','cv+.5p').replace('2*cv+.5p','cv+.5p')
Path('usb30.cir').write_text(s)
Path('bat30.cir').write_text(f"""P1G F2 BAT path J3 to BQ with prescribed load
.step param rev list 0 1
.step param tempcu list 20 70
.step param hum list 25 35
.step param fac list .8 1 1.2
.step param pic list .5 1 1.5
.param rho={{1+.00393*(tempcu-20)}}
.param cuivre={{{pair('J3.1','mOhm_35um')}*.001*rho*35/(hum*fac)}}
.param baril={{.01724*1/(pi*.20*18)*rho}}
Vpack src 0 3.5
Rcell src j 220m
Rbat j u {{cuivre+4*baril}}
Cbat u 0 12u
Icharge u 0 PWL(0 .05 20u .05 21u {{pic}} 300u {{pic}} 301u .05)
.meas tran chute FIND V(j,u) AT=280u
.meas tran diss FIND (V(j,u)*I(Rbat)) AT=280u
.meas tran bas MIN V(u) FROM 20u TO 300u
.tran 0 330u 0 100n
.end
""")
