"""Comparer les données de fabrication sans créer de dossier de production."""
import os,json
os.environ["LC_ALL"]="C"
from pathlib import Path
import tempfile,subprocess,re,hashlib,csv,shutil,collections
def run(*args):
 subprocess.run(['kicad-cli',*map(str,args)],check=True,stdout=subprocess.DEVNULL)
def surfaces(pcb,out):
 out.mkdir()
 run('pcb','export','gerbers','--layers','F.Cu,In1.Cu,In2.Cu,B.Cu,F.Mask,B.Mask,F.Paste,B.Paste,Edge.Cuts','-o',str(out)+'/',pcb)
 run('pcb','export','drill','-o',str(out)+'/',pcb)
 result={}
 for p in out.iterdir():
  if p.suffix=='.gbrjob':continue
  content=b'\n'.join(l for l in p.read_bytes().splitlines() if not l.startswith((b'%TF.CreationDate,',b'G04 Created by KiCad ',b'; DRILL file ',b'; #@! TF.CreationDate,')))
  result[p.name]=hashlib.sha256(content).hexdigest()
 assert len(result)==10
 return result
def drc(pcb,report):
 run('pcb','drc','--schematic-parity','--format=json','--all-track-errors','-o',report,pcb)
 data=json.loads(report.read_text())
 assert not data["unconnected_items"] and not data["schematic_parity"] and not data.get("footprint_errors")
 return collections.Counter(e["type"] for e in data["violations"])
if __name__=="__main__":
 with tempfile.TemporaryDirectory() as d:
  d=Path(d);res=[]
  for rev in ('154-chgled','155-serigraphie'):
   src=Path('..')/rev
   folder=d/rev
   shutil.copytree(src/'KiCad',folder)
   board=folder/'Cyclope.kicad_pcb'
   res.append(surfaces(board,d/(rev+'-preuves')))
   prefix='H'+rev[:3]
   erc=Path(prefix+'-erc.json')
   run("sch","erc","--format=json",'-o',erc,board.with_suffix('.kicad_sch'))
   assert not any(s["violations"] for s in json.loads(erc.read_text())["sheets"])
   assert drc(board,Path(prefix+'-reference.json'))=={'clearance':47,'track_width':39,'copper_edge_clearance':22}
   for ext in ('pro','dru'):
    shutil.copy(src/'essai'/('Cyclope.kicad_'+ext),folder)
   assert not drc(board,Path(prefix+'-essai.json'))
   dru=folder/'Cyclope.kicad_dru'
   dru.write_text(dru.read_text().replace('0.10mm','0.1016mm'))
   rep=Path(prefix+'-1016.json')
   print(prefix,drc(board,rep))
  with open('Identite.csv','w') as f:
   w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['Fichier','SHA256_H154','SHA256_H155','Identique'])
   for n,a in sorted(res[0].items()):w.writerow([n,a,res[1][n],int(res[1][n]==a)])
  assert res[0]==res[1]
