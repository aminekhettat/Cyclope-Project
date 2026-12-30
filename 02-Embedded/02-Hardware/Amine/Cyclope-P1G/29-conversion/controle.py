"""Contrôle indépendant des perçages et des longueurs sur la carte exportée."""
import pcbnew as k,math,csv,re
from pathlib import Path
from shapely import box,Point
b=k.LoadBoard('KiCad/Principal.kicad_pcb')
def xy(v):return (v.x/1e6,v.y/1e6)
def net(x):return x.GetNetname().split('/')[-1]
pads=[]
for f in b.GetFootprints():
 for pad in f.Pads():
  if not pad.GetNumber():continue
  bb=pad.GetBoundingBox()
  pads.append((box(*xy(bb.GetOrigin()),*xy(bb.GetEnd())),f.GetReference()+'.'+pad.GetNumber()))
def save(name,rows):
 with open(name+'.csv','w') as stream:
  w=csv.writer(stream,delimiter=';');w.writerows(rows)
vias=[['réseau','x','y','proche','marge_perçage_mm']];traces=[['réseau','largeur_mm','longueur_mm','R20_mOhm_35um','R20_mOhm_25um']]
for t in b.GetTracks():
 if isinstance(t,k.PCB_VIA):
  x,y=xy(t.GetPosition())
  gap,ref=min((p.distance(Point(x,y))-t.GetDrillValue()/2e6,r) for p,r in pads)
  vias.append([net(t),x,y,ref,round(gap,4)])
 else:
  l=t.GetLength()/1e6;w=t.GetWidth()/1e6
  traces.append([net(t),w,round(l,6),*[round(17.24*l/(w*h),6) for h in [35,25]]])
save('vias',vias);save('segments',traces)
for n in ('LX1','LX2','FB'):
 s=[r for r in traces[1:] if r[0]==n]
 print(n,*[round(sum(r[i] for r in s),4) for i in [2,3,4]])
print(min(r[-1] for r in vias[1:]))
assert min(r[-1] for r in vias[1:])>=.15
assert {z.GetNetname() for z in b.Zones()}=={'V33','GND'}
report=Path('drc.rpt').read_text()
assert re.findall(r'Found (\d+)',report)==['0','349','0']
assert all('/'+n+']' not in report for n in ('LX1','LX2','FB'))
import sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
results=lire('cuivre29',96)
for row in results:
 h,T,I,delta,etch=[float(row[n]) for n in ['hum','tempcu','iavg','di','etch']]
 R=sum(.01724*l/(w-etch)/h for n,w,l,*_ in traces[1:] if n in ('LX1','LX2'))*(1+.00393*(T-20))
 calc=(I*I+delta**2/12)*R
 row['calcul_W']=calc
 row['ecart_pct']=100*(row['perte']/calc-1)
assert max(abs(row['ecart_pct']) for row in results)<1
save('pertes',[results[0].keys()]+[r.values() for r in results])
for key in ('perte','crete','ecart_pct'):print(key,max(r[key] for r in results))
