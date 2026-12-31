"""Comparer cuivre, brochage et achats de la paire au lot précédent."""
import csv,pcbnew as k,xml.etree.ElementTree as ET
from pathlib import Path
def read(n):return list(csv.DictReader(open(n,encoding='utf-8-sig'),delimiter=';'))
def nets(p):
 a=ET.parse(p)
 return {(x.get('ref'),x.get('pin')):n.get('name').split('/')[-1] for n in a.findall('.//net') for x in n.findall('node')}
def refs(p):
 return {r.get('ref'):tuple(r.findtext(x) or '' for x in ('value','footprint','fields/field[@name="MPN"]','fields/field[@name="LCSC"]')) for r in ET.parse(p).findall('.//comp')}
def audit(old,new,xml,bom,change,add):
 a=nets(old);b=nets(new)
 if new=='Principal.xml':
  assert (a.pop(('C43','1')),a.pop(('C43','2')))==('UV','GND')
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
v=audit('../91-uvlo/Protege.xml','Protege.xml','KiCad/Protege.kicad_pcb','nomenclature.csv',{},{})
m=audit('../91-uvlo/Principal.xml','Principal.xml','KiCad/Marge/Principal.kicad_pcb','nomenclature-Marge.csv',{},{('D6','2'):'UV',('D6','1'):'GND'})
for i,n in enumerate('SYS GND MR_N PB RUN_EN INH'.split(),1):
 assert m['J4',str(i)]==n and v['J1',str(i)]==('EN' if i==5 else n)
items={}
for row in read('../91-uvlo/ensemble.csv'):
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
assert len(items)==209 and len(set(items.values()))==68
base=read('../91-uvlo/liaisons.csv')
assert len(base)==6
with open('liaisons.csv','w') as f:
 w=csv.DictWriter(f,base[0],delimiter=';',lineterminator='\n');w.writeheader()
 for i,r in enumerate(base,1):
  assert r['départ']=='J4.'+str(i) and r['arrivée']=='J1.'+str(i)
  r['signal']=m['J4',str(i)];r['réseau']=v['J1',str(i)]
  w.writerow(r)
old=k.LoadBoard('../91-uvlo/KiCad/Marge/Principal.kicad_pcb')
now=k.LoadBoard('KiCad/Marge/Principal.kicad_pcb')
for f in old.GetFootprints():
 t=now.FindFootprintByReference(f.GetReference())
 if f.GetReference()=='C43':continue
 assert t.GetPosition()==f.GetPosition() and t.GetOrientationDegrees()==f.GetOrientationDegrees()
def copper(b):
 return {(t.GetNetname().split('/')[-1].replace('ARM','INH'),t.GetLayer(),tuple(t.GetStart()),tuple(t.GetEnd()),t.GetWidth(0) if isinstance(t,k.PCB_VIA) else t.GetWidth()) for t in b.GetTracks()}
assert {t[0] for t in copper(old)^copper(now)}=={'UV','GND'}
for name in ['Protege','Principal']:
 assert 'ARM' not in [net for (ref,i),net in nets(name+'.xml').items() if ref in ('TP41','J1','J4')]
diode=now.FindFootprintByReference('D6')
assert diode.IsFlipped()
for i,n,y in [('1','GND',65.945),('2','UV',66.355)]:
 p=diode.FindPadByNumber(i)
 assert p.GetNetname().split('/')[-1]==n and tuple(k.ToMM(p.GetPosition()))==(110.08,y)
 assert sorted(k.ToMM(p.GetSize()))==[.17,.28]
 print('D6',i,n,k.ToMM(p.GetPosition()),'mm')
