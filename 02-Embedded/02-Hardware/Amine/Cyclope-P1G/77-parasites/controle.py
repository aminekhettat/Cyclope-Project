import csv,xml.etree.ElementTree as ET
from pathlib import Path
import pcbnew as k
def read(n):return list(csv.DictReader(open(n,encoding='utf-8-sig'),delimiter=';'))
def board(name):return k.LoadBoard(str(Path(name).resolve()))
old=board('../21-humidite/KiCad/Limite/Touches.kicad_pcb')
new=board('KiCad/Touches.kicad_pcb')
root=ET.parse('nets.xml')
pins={(p.get('ref'),p.get('pin')):n.get('name').lstrip('/') for n in root.findall('.//net') for p in n.findall('node')}
for f in old.GetFootprints():
 n=f.GetReference();g=new.FindFootprintByReference(n)
 assert g.GetPosition()==f.GetPosition() and g.GetOrientationDegrees()==f.GetOrientationDegrees()
 for p in f.Pads():assert p.GetNetname()==g.FindPadByNumber(p.GetNumber()).GetNetname()
def traces(b):
 return sorted((t.GetNetname(),tuple(t.GetStart()),tuple(t.GetEnd())) for t in b.GetTracks() if t.IsOnLayer(k.F_Cu))
assert traces(old)==traces(new)
items={}
for row in read('../76-depart/ensemble.csv'):
 for r in row['lot_repere'].split():items[r.replace('75T-','77T-')]=(row['code'],row['MPN'])
for r in read('../73-veille/nomenclature.csv'):
 ref=r['Repère']
 if ref[0] in 'RJ':ref=ref[0]+str(int(ref[1:])+10)
 for j,n in enumerate(r['Réseaux_par_broche'].split(),1):
  if n!='NC':assert pins[ref,str(j)]==n
 if r['LCSC']:items['77T-'+ref]=(r['LCSC'],r['MPN'])
items["77T-C3"]=("C1518207","GRM1555C1H332JE01D")
items["P-R404"]=items["14V-R1"]
assert pins["C3","1"]=="WDI" and pins["C3","2"]=="GND"
for c in root.findall('.//comp'):
 ref=c.get('ref')
 if ref.startswith('J'):continue
 f={x.get('name'):x.text for x in c.findall('fields/field')}
 assert items['77T-'+ref]==(f['LCSC'],f['MPN']),ref
with open('ensemble.csv','w',encoding='utf-8-sig') as file:
 w=csv.writer(file,delimiter=';');w.writerow(['code','MPN','quantite','lot_repere'])
 for pair in sorted(set(items.values())):
  refs=sorted(r for r in items if items[r]==pair)
  w.writerow([*pair,len(refs),' '.join(refs)])
print(len(items),len(set(items.values())),len(traces(new)))
