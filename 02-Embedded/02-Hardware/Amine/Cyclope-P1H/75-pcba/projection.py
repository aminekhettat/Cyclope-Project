"""Recomposer les ouvertures de pâte par empreinte sur un support éphémère, sans routage."""
import csv,subprocess,tempfile
from pathlib import Path
import pcbnew as k
from pochoir import gerber
def read(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.reader(f,delimiter=';'))[1:]
def module(name,folder=Path('.')):
 lib,part=name.split(':')
 lib=(folder/'KiCad' if lib=='Cyclope' else Path('/usr/share/kicad/footprints'))/(lib+'.pretty')
 f=k.FootprintLoad(str(lib),part)
 assert f,name
 return f
base=k.LoadBoard('../../Cyclope-P1E/Dossier/P1A.kicad_pcb')
def footprint(src,ref):
 if ref=='U4':return base.FindFootprintByReference('U4').Duplicate()
 if src.startswith('P1E '):return base.FindFootprintByReference(src.split()[1]).Duplicate()
 if src.startswith('JST_'):return module('Connector_JST:'+src)
 if src.startswith('SOT-353'):return module('Package_TO_SOT_SMD:'+src)
 folder,r=src.split();folder=Path(folder)
 row,=[i for i in read(folder/'nomenclature.csv') if i[0]==r]
 return module(row[4],folder)
with tempfile.TemporaryDirectory() as t:
 b=k.BOARD();b.SetCopperLayerCount(4);n=0
 for ref,kind,code,x,y,a,src in read('../69-surface/empreintes.csv'):
  if kind=='Test' or ref=='Q601':continue
  fp=footprint(src,ref)
  fp.SetReference(ref);fp.SetPosition(k.VECTOR2I_MM(25+23*(n%11),20+30*(n//11)))
  b.Add(fp);fp.thisown=False;n+=1
 assert n==121
 p=Path(t)/'H75.kicad_pcb';k.SaveBoard(str(p),b)
 subprocess.run(['kicad-cli','pcb','export','gerbers','-l','F.Paste,B.Paste','-o',t+'/',p],check=True,capture_output=True)
 with open('projection.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Face Ouvertures Somme_mm2 Union_mm2'.split())
  for suf in ('gtp','gbp'):
   vals=gerber(next(Path(t).glob('*.'+suf)))
   print(suf,vals);w.writerow([suf,*vals])
