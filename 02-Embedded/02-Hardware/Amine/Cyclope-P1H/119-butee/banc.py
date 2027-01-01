from positions import *
import subprocess,shutil,tempfile,re
moves={'J2':(17.06,-2.25),'J3':(25.5,-.4),'TP9':(10.5,-9.6),'TP17':(10.5,-7.3),
'R24':(10.5,3.8),'R25':(10.5,5.3),'C17':(21.3,1.3),'C18':(21.3,-2.8),'C19':(21.3,-.75),
'C22':(21.3,2.7),'C21':(22,5.1)}
with tempfile.TemporaryDirectory() as d:
 work=Path(d)/'copie'
 shutil.copytree(src.parent,work)
 assert b.GetCopperLayerCount()==4 and not list(b.GetTracks())
 for tag in ['brut','decale']:
  for n,p in moves.items():
   if n=='J2' or tag=='decale':b.FindFootprintByReference(n).SetPosition(pos(*p))
  k.SaveBoard(str(work/src.name),b)
  output=Path(tag+'.rpt').resolve()
  subprocess.run(['kicad-cli','pcb','drc','--schematic-parity','--all-track-errors','--severity-error','-o',str(output),src.name],cwd=work,check=True,capture_output=True)
  print(tag,re.findall('Found (\\d+)',output.read_text()))
 with open('positions.csv','w') as stream:
  w=csv.writer(stream,delimiter=';',lineterminator='\n');w.writerow(['ref','X','Z','xmin','xmax','zmin','zmax'])
  for n,p in moves.items():w.writerow([n,*p,*box(b.FindFootprintByReference(n))])
