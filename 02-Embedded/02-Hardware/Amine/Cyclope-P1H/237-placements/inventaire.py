import pcbnew as k,csv,subprocess
from pathlib import Path
src=Path('../227-sda/Liaisons')
b=k.LoadBoard(str(src/'Cyclope.kicad_pcb'))
def xy(p):return [round(v/1e6,6) for v in (p.x,p.y)]
def refs(b):
 for f in b.GetFootprints():
  for p in f.Pads():
   yield [f.GetReference(),b.GetLayerName(f.GetLayer()),*xy(f.GetPosition()),f.GetOrientationDegrees(),int(f.IsLocked()),p.GetNumber(),p.GetNetname(),*xy(p.GetPosition()),*xy(p.GetSize())]
def traces(b):
 for t in b.GetTracks():
  yield [t.GetNetname(),b.GetLayerName(t.GetLayer()) if not isinstance(t,k.PCB_VIA) else 'via',*xy(t.GetStart()),*xy(t.GetEnd()),(t.GetWidth(k.F_Cu) if isinstance(t,k.PCB_VIA) else t.GetWidth())/1e6,int(t.IsLocked()),t.m_Uuid.AsString()]
def save(n,h,rows):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(rows)
if __name__=='__main__':
 print(k.GetBuildVersion(),subprocess.check_output(['kicad-cli','version']).decode(),len(list(b.GetFootprints())))
 save('Implantation','Ref Face X Y Deg Verrou Pad Net Px Py W H',refs(b))
 save('Routage','Net Couche X1 Y1 X2 Y2 W Verrou UUID',traces(b))
