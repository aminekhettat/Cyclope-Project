import csv,subprocess,re,tempfile,math,pcbnew as k
from pathlib import Path
import xml.etree.ElementTree as ET
def lire(p):return list(csv.DictReader(open(p,encoding='utf-8-sig'),delimiter=';'))
def reseaux(p):
 return {(x.get('ref'),x.get('pin')):n.get('name').lstrip('/') for n in ET.parse(p).findall('.//net') for x in n.findall('node')}
with tempfile.TemporaryDirectory() as d:
 p=Path(d)/'temoin.xml'
 subprocess.run(['kicad-cli','sch','export','netlist','--format','kicadxml','-o',p,'../24-detrompage/KiCad/Protege.kicad_sch'],check=True)
 old=reseaux(p)
new=reseaux('nets.xml')
assert old.items()<=new.items()
print(len(old),len(new))
a=k.LoadBoard('KiCad/Protege.kicad_pcb')
b=k.LoadBoard('../24-detrompage/KiCad/Protege.kicad_pcb')
for f in b.GetFootprints():
 t=a.FindFootprintByReference(f.GetReference())
 for p in f.Pads():
  p2=t.FindPadByNumber(p.GetNumber())
  assert math.dist(tuple(p.GetPosition()),tuple(p2.GetPosition()))<=1 and p.GetNetname()==p2.GetNetname(),f.GetReference()
for board in (b,a):
 print(board.GetCopperLayerCount(),k.ToMM(board.GetDesignSettings().GetBoardThickness()),len(board.GetFootprints()),sum(isinstance(t,k.PCB_VIA) for t in board.GetTracks()),round(sum(t.GetLength() for t in board.GetTracks() if not isinstance(t,k.PCB_VIA))/1e6,2))
base={x['code']:[x['MPN'],x['lot_repere'].split()] for x in lire('../64-reprise/ensemble.csv')}
cat={x['code']:x for x in lire('../65-tempe/catalogue.csv')}
cat.update({x['code']:x for x in lire('catalogue.csv')})
for path,label in [('nomenclature.csv','V'),('Sonde/nomenclature.csv','A'),('Sonde/nomenclature.csv','B')]:
 for r in lire(path):
  if not r['LCSC']:continue
  name=r['Repère'];code=r['LCSC'];mpn=r['MPN']
  if (name,'1') in old and label=='V':
   assert '14V-'+name in base[code][1]
   continue
  assert cat[code]['etat']=='InStock' and cat[code]['lu']==mpn
  m,li=base.setdefault(code,[mpn,[]]);assert m==mpn;li.append('67'+label+'-'+name)
with open('ensemble.csv','w',encoding='utf-8-sig') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['code','MPN','quantite','lot_repere'])
 for c,(m,rs) in sorted(base.items()):w.writerow([c,m,len(rs),' '.join(rs)])
print('Références et positions',len(base),sum(len(rs) for m,rs in base.values()))
# Régression sur tous les réseaux et conducteurs de la révision 66.
def signature(p):
 b=k.LoadBoard(str(p))
 tracks=sorted((t.GetNetname(), t.GetLayer(),tuple(t.GetStart()),tuple(t.GetEnd()),t.GetWidth(k.F_Cu) if isinstance(t,k.PCB_VIA) else t.GetWidth(),t.GetDrillValue() if isinstance(t,k.PCB_VIA) else 0) for t in b.GetTracks())
 pins=sorted((f.GetReference(),p.GetNumber(),p.GetNetname(),tuple(p.GetPosition()),tuple(p.GetSize())) for f in b.GetFootprints() for p in f.Pads())
 return tracks,pins
for p in ('KiCad/Protege.kicad_pcb','Sonde/KiCad/Sonde.kicad_pcb'):
 assert signature(p)==signature(Path('../66-fils')/p)
print('Pistes, vias et pastilles identiques au lot 66')
