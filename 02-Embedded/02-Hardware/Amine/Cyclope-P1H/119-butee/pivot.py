from positions import *
import subprocess,shutil,tempfile,re
moves={'J2':(17.06,-2.25),'J3':(23.4,-.7),'TP9':(10.5,-9.6),'TP17':(10.5,-7.4),
'R24':(10.5,3.8),'R25':(10.5,5.3),'C17':(20.65,5.9),'C18':(20.65,3.9),'C19':(21.75,3.9),
'C22':(21.75,5.9),'C21':(10.6,-1.7),'TP1':(10.5,2.1),'TP14':(10.5,-5.3)}
with tempfile.TemporaryDirectory() as d:
 work=Path(d)/'copie'
 shutil.copytree(src.parent,work)
 assert b.GetCopperLayerCount()==4 and not list(b.GetTracks())
 for n,p in moves.items():
  f=b.FindFootprintByReference(n);f.SetPosition(pos(*p))
  if n=="J3":f.SetOrientationDegrees(0)
  if n in ("C17","C18","C19","C22","C21"):f.SetOrientationDegrees(90)
 k.SaveBoard(str(work/src.name),b)
 output=Path('pivot.rpt').resolve()
 subprocess.run(['kicad-cli','pcb','drc','--schematic-parity','--all-track-errors','--severity-error','-o',str(output),src.name],cwd=work,check=True,capture_output=True)
 print(re.findall('Found (\\d+)',output.read_text()))
 with open('pivot.csv','w') as stream:
  w=csv.writer(stream,delimiter=';',lineterminator='\n');w.writerow(['ref','X','Z','xmin','xmax','zmin','zmax'])
  for n,p in moves.items():w.writerow([n,*p,*box(b.FindFootprintByReference(n))])
