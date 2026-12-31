"""Chemins de cuivre par orientation du connecteur. Les vias traversants comptent pour 1 mm, In5 est supposée à 0,75 mm du dessus."""
import pcbnew as k,math,csv,heapq
def xy(v):return (v.x/1e6,v.y/1e6)
rows=[]
for lot,path in [(59,"../59-paire/KiCad/Paire"),(60,"KiCad/Couloir")]:
 b=k.LoadBoard(path+'/Principal.kicad_pcb')
 for n in ('USB_DM','USB_DP','DP','DM','CC1','CC2'):
  if n=='CC2' and lot==45:continue
  graph={}
  def edge(a,c,w):
   graph.setdefault(a,[]).append((c,w))
   graph.setdefault(c,[]).append((a,w))
  for t in b.GetTracks():
   if t.GetNetname().split('/')[-1]!=n:continue
   p=xy(t.GetStart());q=xy(t.GetEnd())
   if isinstance(t,k.PCB_VIA):
    edge((*p,k.F_Cu),(*p,k.B_Cu),1)
    if lot==60 and n in ("USB_DP","USB_DM") and p!=(109.1,76.85):
     edge((*p,k.F_Cu),(*p,k.In5_Cu),.75)
     edge((*p,k.In5_Cu),(*p,k.B_Cu),.25)
    if n=="CC1":edge((*p,k.B_Cu),(*p,k.In2_Cu),.75)
   else:edge((*p,t.GetLayer()),(*q,t.GetLayer()),math.dist(p,q))
  def pin(r,i):
   pad=b.FindFootprintByReference(r).FindPadByNumber(i)
   assert pad.GetNetname().split('/')[-1]==n
   p=xy(pad.GetPosition())
   q=min([q for q in graph if pad.IsOnLayer(q[2])],key=lambda q:math.dist(q[:2],p))
   assert math.dist(q[:2],p)<.06,(r,i,p,q)
   return q
  def length(src,dst):
   queue=[(0,src)];done=set()
   while queue:
    d,a=heapq.heappop(queue)
    if a==dst:return round(d,5)
    if a in done:continue
    done.add(a)
    for c,w in graph[a]:heapq.heappush(queue,(d+w,c))
   raise ValueError(n)
  if n.startswith('CC'):
   one=n=='CC1'
   rows.append([lot,n,'A' if one else 'B',length(pin('J1','A5' if one else 'B5'),pin('R1' if one else 'R2','1')),length(pin('J1','A5' if one else 'B5'),pin('D3' if one else 'D4','1'))])
  else:
   r,tv,i,u=('R19','D1','6','14') if n.endswith('P') else ('R20','D2','7','13')
   for o in 'AB':
    if n.startswith('USB'):
     a=pin('J1',o+i)
     rows.append([lot,n,o,length(a,pin(r,'1')),length(a,pin(tv,'1')),round((length(a,pin(tv,'1'))+length(pin(tv,'1'),pin(r,'1'))-length(a,pin(r,'1')))/2,5)])
    else:rows.append([lot,n,o,length(pin(r,'2'),pin('U4',u)),''])
for r in rows:print(*r)
with open('chemins.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['lot','signal','orientation','vers_resistance_mm','vers_TVS_mm','branche_mm']);w.writerows([r+['']*(6-len(r)) for r in rows])
with open('ecarts.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['lot','contact','Dplus_mm','Dmoins_mm','delta_mm','delta_ps_6ps_mm'])
 for lot in (59,60):
  for o in 'AB':
   x={r[1]:r[3:] for r in rows if r[0]==lot and r[2]==o}
   dm=x['USB_DM'][0]+x['DM'][0]
   dp=x['USB_DP'][0]+x['DP'][0]
   w.writerow([lot,o,*[round(v,5) for v in (dp,dm,dm-dp,6*(dm-dp))]])
   if lot==59:assert max(abs(x[n][2]) for n in ('USB_DM','USB_DP'))<.00002
   if lot==60:
    assert max(abs(x[n][2]) for n in ('USB_DM','USB_DP'))<.00002
    assert abs(dp-(5.64056+30.31396+6.88554+(2.02426 if o=='A' else 1.02426)))<.00002
    assert abs(dm-(9.35122+37.02584+(.88284 if o=='A' else 2.24852)))<.00002
