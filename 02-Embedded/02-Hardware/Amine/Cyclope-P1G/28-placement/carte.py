"""Importer le schéma par la netlist KiCad, reconstruire le PCB témoin sans anciens réseaux."""
from base import *
import subprocess,shutil,xml.etree.ElementTree as ET
D=Path('KiCad')
sch=str(D/'Principal.kicad_sch')
xml=ET.fromstring(subprocess.check_output(['kicad-cli','sch','export','netlist','--format','kicadxml','-o','/dev/stdout',sch]))
root=re.search(r'\(uuid "([^"]+)"',Path(sch).read_text())[1]
nets={(p.get('ref'),p.get('pin')):v.get('name') for v in xml.findall('.//net') for p in v.findall('node')}
ancienPCB=board;board=k.BOARD();board.SetCopperLayerCount(4);board.GetDesignSettings().SetBoardThickness(1000000)
for item in ancienPCB.GetDrawings():
 if item.GetLayer()==k.Edge_Cuts:board.Add(item.Duplicate())
for n in sorted(set(nets.values())):
 if not board.FindNet(n):board.Add(k.NETINFO_ITEM(board,n))
P={r['repère']:r for r in read('placement.csv')}
assert set(P)==set(nomen)
for c in xml.findall('.//comp'):
 ref=c.get('ref');r=P[ref]
 a,b=c.findtext('footprint').split(':')
 f=k.FootprintLoad(str(D/(a+'.pretty')),b) if a in ('Cyclope','Boutons') else fetch(ref)
 f.SetFPID(k.LIB_ID(a,b));f.SetReference(ref);f.SetValue(c.findtext('value'))
 f.SetPath(k.KIID_PATH('/'+root+c.find('sheetpath').get('tstamps')+c.findtext('tstamps')))
 f.SetSheetfile(c.find('property[@name="Sheetfile"]').get('value'))
 f.SetSheetname(c.find('property[@name="Sheetname"]').get('value'))
 for t in (f.Reference(),f.Value()):t.SetVisible(False)
 board.Add(f)
 f.SetPosition(k.VECTOR2I_MM(float(r['x']),float(r['y'])))
 if r['dos']=='1':f.Flip(f.GetPosition(),k.FLIP_DIRECTION_TOP_BOTTOM)
 f.SetOrientationDegrees(float(r['angle']))
 for pad in f.Pads():
  num=pad.GetNumber()
  if num:pad.SetNet(board.FindNet(nets[ref,num]))
pcb=str(D/'Principal.kicad_pcb')
k.SaveBoard(pcb,board)
shutil.copyfile("../26-commande/KiCad/Principal.kicad_pro",D/"Principal.kicad_pro")
for cmd in [['sch','erc','--exit-code-violations','-o','erc.rpt',sch],['pcb','drc','--schematic-parity','--all-track-errors','-o','drc.rpt',pcb]]:
 subprocess.run(['kicad-cli',*cmd],check=True)
