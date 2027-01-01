from positions import *
import subprocess,shutil,tempfile,re
moves={'J2':(16.7,-2.25),'J3':(23.05,-.7),'TP9':(10.5,-9.6),'TP17':(10.5,-7.4),
'R24':(10.1,1.9),'R25':(11.2,1.9),'C17':(20.65,5.65),'C18':(20.65,3.6),'C19':(21.75,3.6),
'C22':(21.75,5.65),'C21':(10.6,4.75),'TP1':(36.5,-10.65),'TP14':(10.5,-5.3)}
with tempfile.TemporaryDirectory() as d:
 work=Path(d)/'copie'
 shutil.copytree(src.parent,work)
 assert b.GetCopperLayerCount()==4 and not list(b.GetTracks())
 for n,p in moves.items():
  f=b.FindFootprintByReference(n);f.SetPosition(pos(*p))
  if n=="J3":f.SetOrientationDegrees(0)
  if n in ("R24","R25","C17","C18","C19","C22","C21"):f.SetOrientationDegrees(90)
 k.SaveBoard(str(work/src.name),b)
 output=Path('solution.rpt').resolve()
 subprocess.run(['kicad-cli','pcb','drc','--schematic-parity','--all-track-errors','--severity-error','-o',str(output),src.name],cwd=work,check=True,capture_output=True)
 print(re.findall('Found (\\d+)',output.read_text()))
 with open('solution.csv','w') as stream:
  w=csv.writer(stream,delimiter=';',lineterminator='\n');w.writerow(['ref','X','Z','xmin','xmax','zmin','zmax'])
  for n,p in moves.items():w.writerow([n,*p,*box(b.FindFootprintByReference(n))])
