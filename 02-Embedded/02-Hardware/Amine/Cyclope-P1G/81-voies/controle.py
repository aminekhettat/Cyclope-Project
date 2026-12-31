import csv,subprocess,re,tempfile,math,pcbnew as k
from pathlib import Path
import xml.etree.ElementTree as ET
def lire(p):return list(csv.DictReader(open(p,encoding='utf-8-sig'),delimiter=';'))
def reseaux(p):
 return {(x.get('ref'),x.get('pin')):n.get('name').lstrip('/') for n in ET.parse(p).findall('.//net') for x in n.findall('node')}
with tempfile.TemporaryDirectory() as d:
 p=Path(d)/'temoin.xml'
 subprocess.run(['kicad-cli','sch','export','netlist','--format','kicadxml','-o',p,'../80-effacement/KiCad/Protege.kicad_sch'],check=True)
 old=reseaux(p)
new=reseaux('nets.xml')
changes={('U2','13'):('ARM','PERMIT'),('U4','1'):('SAFE','PERMIT'),('U8','1'):('SAFE','WDOUT'),('R13','2'):('SAFE','WDOUT'),('U9','3'):('SAFE','WDOUT')}
for key in changes:
 assert (old[key],new[key])==changes[key];del old[key]
assert {k[0] for k in set(new)-set(old)-set(changes)}=={'U3','C10','R27','R28','R29'}
assert old.items()<=new.items()
print(len(old),len(new))
a=k.LoadBoard('KiCad/Protege.kicad_pcb')
b=k.LoadBoard('../80-effacement/KiCad/Protege.kicad_pcb')
for f in b.GetFootprints():
 if f.GetReference() in ("U3","C10"):continue
 t=a.FindFootprintByReference(f.GetReference())
 for p in f.Pads():
  p2=t.FindPadByNumber(p.GetNumber())
  assert math.dist(tuple(p.GetPosition()),tuple(p2.GetPosition()))<=1 and (p.GetNetname()==p2.GetNetname() or (f.GetReference(),p.GetNumber()) in changes),f.GetReference()
for board in (b,a):
 print(board.GetCopperLayerCount(),k.ToMM(board.GetDesignSettings().GetBoardThickness()),len(board.GetFootprints()),sum(isinstance(t,k.PCB_VIA) for t in board.GetTracks()),round(sum(t.GetLength() for t in board.GetTracks() if not isinstance(t,k.PCB_VIA))/1e6,2))
for ref,want in {'U2':'SAFE AON RELEASE AON ARM NC GND NRUN RUN AON NHOLD NRUN PERMIT AON','R13':'NTIME WDOUT','R4':'DS VALID','U8':'WDOUT GND NRUN ALIVE AON','U9':'WDI GND WDOUT VALID AON ALIVE','J6':'WDI','U3':'NC VALID GND MR_N AON','R27':'ARM PERMIT','R28':'PERMIT GND','R29':'WDOUT SAFE','C10':'AON GND','U4':'PERMIT GND MR_N CT SYS SYS','C16':'AON GND','C17':'AON GND','R26':'WDI GND','C18':'WDI GND'}.items():
 for i,n in enumerate(want.split(),1):
  if n=="NC":continue
  assert new[ref,str(i)]==n==a.FindFootprintByReference(ref).FindPadByNumber(str(i)).GetNetname().lstrip('/')
for net in ('SAFE','PERMIT','WDOUT','VALID','NRUN','WDI','ALIVE','MR_N','HOTA','HOTB','TEMPA','TEMPB'):
 tracks=[t for t in a.GetTracks() if t.GetNetname()=='/'+net]
 print(net,round(sum(t.GetLength() for t in tracks if not isinstance(t,k.PCB_VIA))/1e6,3),sum(isinstance(t,k.PCB_VIA) for t in tracks))
items={}
for row in lire('../77-parasites/ensemble.csv'):
 for r in row['lot_repere'].split():
  if r.startswith(('67V-','14V-','77T-')):continue
  items[r]=row['code'],row['MPN']
for code,file in [('81V','nomenclature.csv'),('21T','../21-humidite/Limite.csv')]:
 for r in lire(file):
  if r['LCSC']:items[code+'-'+r['Repère']]=(r['LCSC'],r['MPN'])
with open('ensemble.csv','w',encoding='utf-8-sig') as file:
 w=csv.writer(file,delimiter=';',lineterminator='\n');w.writerow(['code','MPN','quantite','lot_repere'])
 for pair in sorted(set(items.values())):
  refs=sorted(r for r in items if items[r]==pair)
  w.writerow([*pair,len(refs),' '.join(refs)])
print('total',len(items),len(set(items.values())))
def pad(b,r,i):
 return b.FindFootprintByReference(r).FindPadByNumber(str(i)).GetNetname().split('/')[-1]
boards=[]
for name,src in [('Touches','../21-humidite/KiCad/Limite/Touches'),('Principal','../77-parasites/KiCad/Marge/Principal')]:
 for t,cmd,opts in [('sch','erc',[]),('pcb','drc',['--all-track-errors','--schematic-parity'])]:
  subprocess.run(['kicad-cli',t,cmd,'--exit-code-violations',*opts,'-o',name+'-'+cmd+'.rpt',src+'.kicad_'+t],check=True)
 boards.append(k.LoadBoard(src+'.kicad_pcb'))
t,p=boards
for i in range(1,7):assert pad(t,'J1',i)==pad(p,'J5',i)
assert pad(p,'TP46',1)==pad(a,'J6',1)=='WDI'
for i,n in enumerate(['SYS','GND','MR_N','PB','RUN_EN','ARM'],1):
 assert pad(p,'J4',i)==n and pad(a,'J1',i)==('EN' if i==5 else n)
