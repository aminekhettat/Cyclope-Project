from pathlib import Path
"""Comparer cuivre, brochage et achats de la paire au lot précédent."""
import csv,pcbnew as k,xml.etree.ElementTree as ET
from pathlib import Path
def read(n):return list(csv.DictReader(open(n,encoding='utf-8-sig'),delimiter=';'))
def nets(p):
 a=ET.parse(p)
 return {(x.get('ref'),x.get('pin')):n.get('name').split('/')[-1] for n in a.findall('.//net') for x in n.findall('node')}
from functools import lru_cache
@lru_cache(maxsize=None)
def refs(p):
 return {r.get('ref'):tuple(r.findtext(x) or '' for x in ('value','footprint','fields/field[@name="MPN"]','fields/field[@name="LCSC"]')) for r in ET.parse(p).findall('.//comp')}
def audit(old,new,xml,bom,change,add):
 a=nets(old);b=nets(new)
 if new=='Principal.xml':
  change['J4','1']=('SYS','SYS_V')
  for pin,n in zip('A1 A2 B1 B2 C1 C2'.split(),'SYS_V SYS GND unconnected-(U10-CL-PadB2) unconnected-(U10-OC-PadC1) SYS'.split()):
   add['U10',pin]=n
  add['C44','1']='SYS';add['C44','2']='GND'
  assert set(refs(old))<=set(refs(new))
  assert set(refs(new))-set(refs(old))=={'U10','C44'}
  assert {r for r in refs(old) if refs(old)[r]!=refs(new)[r]}=={'R301'}
 assert {i:(a[i],b[i]) for i in a if b.get(i)!=a[i]}==change
 assert set(i for i in b if i not in a)==set(add) and add.items()<=b.items()
 board=k.LoadBoard(xml)
 cp=refs(new)
 for row in read(bom):
  r=row['Repère']
  f=board.FindFootprintByReference(r)
  assert f and cp[r]==tuple(row[x] for x in ('Valeur','Empreinte','MPN','LCSC')),(r,cp[r],row)
  assert f.GetValue()==cp[r][0],r
  for i,net in enumerate(row.get('Réseaux_par_broche','').split(),1):
   if net!='NC':assert b[r,str(i)]==net,(r,i)
 for (r,i),net in b.items():
  p=board.FindFootprintByReference(r).FindPadByNumber(i)
  assert p.GetNetname().split('/')[-1]==net,(r,i,net)
 print(new,len(cp),'références',len(b),'broches',sum(isinstance(t,k.PCB_VIA) for t in board.GetTracks()),'vias',round(sum(t.GetLength()/1e6 for t in board.GetTracks() if not isinstance(t,k.PCB_VIA)),3),'mm')
 return b
v=audit('../90-fronts/Protege.xml','Protege.xml','KiCad/Protege.kicad_pcb','nomenclature.csv',{},{})
m=audit('../90-fronts/Principal.xml','Principal.xml','KiCad/Marge/Principal.kicad_pcb','nomenclature-Marge.csv',{},{})
for i,n in enumerate('SYS GND MR_N PB RUN_EN INH'.split(),1):
 assert m['J4',str(i)]==('SYS_V' if i==1 else n) and v['J1',str(i)]==('EN' if i==5 else n)
items={}
for row in read('../90-fronts/ensemble.csv'):
 for r in row['lot_repere'].split():
  if not r.startswith(('90V-','P-')):items[r]=row['code'],row['MPN']
for code,file in [('90V','nomenclature.csv'),('P','nomenclature-Marge.csv')]:
 for r in read(file):
  if r['LCSC']:items[code+'-'+r['Repère']]=(r['LCSC'],r['MPN'])
with open('ensemble.csv','w',encoding='utf-8-sig') as file:
 w=csv.writer(file,delimiter=';',lineterminator='\n');w.writerow(['code','MPN','quantite','lot_repere'])
 for pair in sorted(set(items.values())):
  refs0=sorted(r for r in items if items[r]==pair)
  w.writerow([*pair,len(refs0),' '.join(refs0)])
print('total',len(items),len(set(items.values())))
assert len(items)==210
base=read('../90-fronts/liaisons.csv')
assert len(base)==6
with open('liaisons.csv','w') as f:
 w=csv.DictWriter(f,base[0],delimiter=';',lineterminator='\n');w.writeheader()
 for i,r in enumerate(base,1):
  assert r['départ']=='J4.'+str(i) and r['arrivée']=='J1.'+str(i)
  r['signal']=m['J4',str(i)];r['réseau']=v['J1',str(i)]
  w.writerow(r)
now=k.LoadBoard('KiCad/Marge/Principal.kicad_pcb')
assert {p for p,n in m.items() if n=='SYS_V'}=={('J4','1'),('U10','A1')}
for j,(pin,x,y) in enumerate([('A1',108.16,63.875),('A2',108.66,63.875),('B1',108.16,64.375),('B2',108.66,64.375),('C1',108.16,64.875),('C2',108.66,64.875)]):
 pad=now.FindFootprintByReference('U10').FindPadByNumber(pin)
 assert tuple(k.ToMM(pad.GetPosition()))==(x,y)
 assert k.ToMM(pad.GetSize().x)==.225
 print(pin,m['U10',pin],x,y)
with open('cablage.csv','w',encoding='utf-8-sig') as f:
 f.write(Path('../95-faisceau/cablage.csv').read_text(encoding='utf-8-sig').replace('J4.1;SYS;','J4.1;SYS_V;'))
u=now.FindFootprintByReference('U10')
from math import hypot
Cu={tuple(p.GetPosition()):p for p in u.Pads() if p.GetNumber()}
Pa={tuple(p.GetPosition()):p for p in u.Pads() if not p.GetNumber()}
assert len(Cu)==6 and Cu.keys()==Pa.keys()
with open('billes.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['bille','cuivre_mm','masque_mm','pate_mm','distance_autre_piste_mm'])
 for pos,p in Cu.items():
  assert p.GetShape()==k.PAD_SHAPE_CIRCLE and p.GetSolderMaskExpansion(k.F_Mask)==50000
  assert p.IsOnLayer(k.F_Cu) and not p.IsOnLayer(k.F_Paste)
  assert Pa[pos].IsOnLayer(k.F_Paste) and not Pa[pos].IsOnLayer(k.F_Cu)
  assert tuple(Pa[pos].GetSize())==(250000,250000)
  def dist(t):
   x,y=pos;a,c=t.GetStart();d,e=t.GetEnd();dx,dy=d-a,e-c
   f=max(0,min(1,((x-a)*dx+(y-c)*dy)/max(1,dx*dx+dy*dy)))
   r=t.GetWidth(k.F_Cu) if isinstance(t,k.PCB_VIA) else t.GetWidth()
   return (hypot(x-a-dx*f,y-c-dy*f)-r/2-112500)*1e-6
  gap=min(dist(t) for t in now.GetTracks() if t.GetLayer()==k.F_Cu and t.GetNetname()!=p.GetNetname())
  assert gap>=.099999
  w.writerow([p.GetNumber(),.225,.325,.25,round(gap,4)])
