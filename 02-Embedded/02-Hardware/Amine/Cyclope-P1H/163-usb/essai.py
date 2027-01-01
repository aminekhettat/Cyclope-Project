"""Sur copie H161, passage USB_DP au dos et décalage de D2."""
from region import *
from controle import drc,run
import json
dest=Path("Direct")
paths={88:[(113.65,72.95),(113.65,72.844),(112.9,72.094),(112.9,71.71),(113.69,70.92),(114.79,70.92),(115.65,71.78),(115.65,72.15)],
52:[(113.415,71.915),(113.415,71.7),(113.805,71.31),(114.36,71.31),(114.85,71.80),(114.85,72.25)],
87:[(114.1,71.915),(114.1,72.15)]}
def make():
 import uuid
 text=(base/file).read_text()
 board=load()
 text=text.replace('(property "Reference" "D1"\n\t\t\t(at 0.875 2.225 0)','(property "Reference" "D1"\n\t\t\t(at 0.875 2.525 0)')
 assert text.count("(at 113.675 72.225 180)")==1
 text=text.replace("(at 113.675 72.225 180)","(at 113.765 71.915 180)")
 text=text.replace('(property "Reference" "D2"\n\t\t\t(at 0.025 0.975 0)','(property "Reference" "D2"\n\t\t\t(at 0.045 1.015 0)')
 removed=[]
 for t in board.GetTracks():
  a,z=xy(t.GetStart()),xy(t.GetEnd())
  if t.GetNetname()=='USB_DP' and (max(a[1],z[1])<=72.4 and min(a[0],z[0])>=114.2 or (a,z)==((114.2,72.4),(113.65,72.95))) or t.GetNetname()=="GND" and t.GetLayer()==k.B_Cu and a in [(113.35,72.15),(113.8,71.7),(114.3,71.7)]:
   removed.append(t.m_Uuid.AsString())
   print(t.GetNetname(),a,z)
 assert len(removed)==13,len(removed)
 for key in removed:
  start=text.index('(uuid "'+key+'")')
  pos=max(text.rfind('\n\t(segment\n',0,start),text.rfind('\n\t(via\n',0,start))
  end=text.index('\n\t)',start)+3
  assert pos>0 and text[pos:end].count('(uuid ')==1
  text=text[:pos]+text[end:]
 for net,points in paths.items():
  for a,c in zip(points,points[1:]):
   key=uuid.uuid5(uuid.NAMESPACE_URL,'cyclope163'+str((a,c)))
   s=f'\n\t(segment (start {a[0]} {a[1]}) (end {c[0]} {c[1]}) (width {0.18 if net==52 else 0.13}) (layer "B.Cu") (net {net}) (uuid "{key}"))'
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
  tracks=[t for t in board.GetTracks() if t.GetNetname()=='USB_DP']
  print(sum(isinstance(t,k.PCB_VIA) for t in tracks),sum(t.GetLength()/1e6 for t in tracks if not isinstance(t,k.PCB_VIA)))
def check(mode):
 with tempfile.TemporaryDirectory() as d:
  folder=Path(d)/'pcb'
  shutil.copytree(dest,folder)
  path=Path(mode+'.json')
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
