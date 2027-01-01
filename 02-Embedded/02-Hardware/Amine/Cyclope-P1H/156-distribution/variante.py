"""Repartir de H155 et élargir BAT sans changement d’axe, de via ou de composant."""
from largeur import *
from controle import run,drc,surfaces
import tempfile,shutil
b=k.LoadBoard(str(base))
def pose(board):
 return sorted((f.GetReference(),xy(f.GetPosition()),f.GetOrientationDegrees(),f.GetLayer(),str(f.GetFPID().GetLibItemName()),f.GetValue(),tuple(sorted((p.GetNumber(),p.GetNetname(),xy(p.GetPosition())) for p in f.Pads()))) for f in board.GetFootprints())
def vias(board):
 return sorted((t.GetNetname(),xy(t.GetPosition()),t.GetDrill(),t.GetWidth(k.F_Cu)) for t in board.GetTracks() if isinstance(t,k.PCB_VIA))
old=pose(b);holes=vias(b)
assert len(old)==166 and len(holes)==319
with open('Elargissements.csv','w') as stream:
 w=csv.writer(stream,delimiter=';',lineterminator='\n');w.writerow(['Couche','X1','Y1','X2','Y2','Avant_um','Apres_um'])
 for layer in [k.In2_Cu,k.B_Cu,k.F_Cu]:
  for t,_,sizes in axes(b,'BAT',layer):
   before=t.GetWidth()//1000
   after=int(min(sizes))
   if after-before<40 or t.GetLength()<200000 or layer==k.F_Cu:continue
   w.writerow([b.GetLayerName(layer),*xy(t.GetStart()),*xy(t.GetEnd()),before,after])
   t.SetWidth(after*1000)
for o in b.GetDrawings():
 if o.GetClass()=='PCB_TEXT' and o.GetText()=='CYCLOPE GEN3 H155':o.SetText('CYCLOPE GEN3 H156')
b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
file=Path('KiCad/Cyclope.kicad_pcb')
k.SaveBoard(str(file),b)
b=k.LoadBoard(str(file))
assert pose(b)==old and vias(b)==holes
assert b.GetBoardThickness()==1000000 if hasattr(b,'GetBoardThickness') else b.GetDesignSettings().GetBoardThickness()==1000000
assert b.GetCopperLayerCount()==4
assert any(o.GetClass()=='PCB_TEXT' and 'H156' in o.GetText() for o in b.GetDrawings())
with tempfile.TemporaryDirectory() as d:
 d=Path(d);folder=d/'KiCad';shutil.copytree('KiCad',folder)
 board=folder/file.name
 for src in base.parent.glob('*.kicad_sch'):assert src.read_bytes()==(folder/src.name).read_bytes()
 run('sch','erc','--format=json','-o','H156-erc.json',board.with_suffix('.kicad_sch'))
 import json
 assert not any(s['violations'] for s in json.loads(Path('H156-erc.json').read_text())['sheets'])
 for mode in ('reference','essai','1016'):
  if mode=='essai':
   for ext in ('pro','dru'):shutil.copy('essai/Cyclope.kicad_'+ext,folder)
  elif mode=='1016':
   dru=folder/'Cyclope.kicad_dru';dru.write_text(dru.read_text().replace('0.10mm','0.1016mm'))
  rep=Path('H156-'+mode+'.json')
  print(mode,drc(board,rep),flush=True)
  def issues(p):
   return sorted((v['type'],v['description'],sorted((i['description'],str(i['pos'])) for i in v['items'])) for v in json.loads(p.read_text())['violations'])
  assert issues(rep)==issues(Path('H155-'+mode+'.json')),mode
 a=surfaces(base,d/'A');z=surfaces(board,d/'Z')
 with open('Comparaison.csv','w') as out:
  w=csv.writer(out,delimiter=';',lineterminator='\n');w.writerow(['Fichier','SHA256_H155','SHA256_H156','Identique'])
  for n in sorted(a):w.writerow([n,a[n],z[n],int(a[n]==z[n])])
 print('Exports modifiés',[n for n in a if a[n]!=z[n]])
 assert {n for n in a if a[n]!=z[n]}=={'Cyclope-In2_Cu.g2','Cyclope-B_Cu.gbl'}
