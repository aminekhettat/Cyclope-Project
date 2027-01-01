"""Supprimer le passage de CLR2_N sur la face avant autour de Q2, sur copie."""
import sys
sys.path.insert(0,'.')
from chercher import *
from controle import drc,run
import json
dest=Path(os.environ["BS_SESSION_TMP"])/"Detour"
points=[(122.55,77.1),(123.7,77.1),(124.30,77.7),(124.30,78.20),(123.92,78.58),(123.92,79.13),(124.4,79.61),(125.55,79.61),(126,79.16),(126,78.29),(125.02,77.31),(125.02,76.73),(125.6,76.15)]
def make():
 import re,uuid
 text=(base/file).read_text()
 for key in ('a5ddd0d9-1059-4511-bc86-83d2847ba815','cbc08e4f-0c76-4f24-93a7-cfbd75b8e7df','0a014232-cb70-4224-bb57-35b3cc8dec8f','94d52115-bac1-4fb2-8c2b-7c41a885767d'):
  start=text.index('(uuid "'+key+'")')
  pos=max(text.rfind('\n\t(segment\n',0,start),text.rfind('\n\t(via\n',0,start))
  end=text.index('\n\t)',start)+3
  assert pos>0 and '(net 28)' in text[pos:end] and text[pos:end].count('(uuid ')==1
  text=text[:pos]+text[end:]
 assert '(net 28 "CLR2_N")' in text
 for a,c in zip(points,points[1:]):
  key=uuid.uuid5(uuid.NAMESPACE_URL,'cyclope162'+str((a,c)))
  s=f'\n\t(segment (start {a[0]} {a[1]}) (end {c[0]} {c[1]}) (width 0.13) (layer "B.Cu") (net 28) (uuid "{key}"))'
  pos=text.index('\n\t(segment\n')
  text=text[:pos]+s+text[pos:]
 with tempfile.TemporaryDirectory() as d:
  cp=Path(d)/'pcb'
  shutil.copytree(base,cp)
  (cp/file).write_text(text)
  b=k.LoadBoard(str(cp/file))
  b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
  shutil.copytree(base,dest,dirs_exist_ok=True);k.SaveBoard(str(dest/file),b)
def confirmer():
 old=load()
 before={n:copper(old,n)[0] for n in cases}
 b=load(dest)
 for n,p in before.items():
  delta=sum(x.symmetric_difference(y).area for x,y in zip(p,copper(b,n)[0]))
  if delta>1e-8:print(n,delta)
  assert n in ('V33','GND') or delta<1e-8
 for board in (old,b):
  tracks=[t for t in board.GetTracks() if t.GetNetname()=='CLR2_N']
  print(sum(isinstance(t,k.PCB_VIA) for t in tracks),sum(t.GetLength()/1e6 for t in tracks if not isinstance(t,k.PCB_VIA)))
def check(mode):
 with tempfile.TemporaryDirectory() as d:
  folder=Path(d)/'pcb'
  shutil.copytree(dest,folder)
  path=Path('premier')/Path(mode+'.json')
  if mode=='erc':
   run('sch','erc','--format=json','-o',path,folder/'Cyclope.kicad_sch')
   assert not any(s['violations'] for s in json.loads(path.read_text())['sheets'])
   return
  if mode!='reference':
   for ext in ('pro','dru'):
    f=folder/('Cyclope.kicad_'+ext)
    shutil.copy(Path('../155-serigraphie/essai')/f.name,f)
   if mode=="030":f.write_text(f.read_text().replace("0.25mm","0.30mm").replace("0.10mm","0.11mm"))
   if mode in ('1016','110'):f.write_text(f.read_text().replace('0.10mm','0.1016mm' if mode=='1016' else '0.11mm'))
  print(drc(folder/file,path))
if __name__=='__main__':
 if sys.argv[1]=='carte':make()
 elif sys.argv[1]=="confirmer":confirmer()
 else:check(sys.argv[1])
