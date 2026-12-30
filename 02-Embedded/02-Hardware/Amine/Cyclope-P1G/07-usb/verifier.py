"""Contrôle d'interface des trois enveloppes sur la même carte BAT6, KiCad 9."""
import csv,pcbnew as k,re,subprocess
from pathlib import Path
src='KiCad/P1A.kicad_pcb'
subprocess.run(['kicad-cli','pcb','drc','--schematic-parity','--all-track-errors','--exit-code-violations','--output','drc.rpt',src],check=True)
b=k.LoadBoard(src)
def project(p):return round(p.x/1e6-70,4),round(70-p.y/1e6,4)
edges=[(project(i.GetStart()),project(i.GetEnd())) for i in b.GetDrawings() if i.GetLayer()==k.Edge_Cuts]
assert len(edges)==10
loop=[edges[0][0]]
while edges:
 a=next(e for e in edges if loop[-1] in e);edges.remove(a)
 loop.append(a[1] if a[0]==loop[-1] else a[0])
assert loop[0]==loop[-1]
with open('contour.csv','w') as f:csv.writer(f,delimiter=';').writerows([['X_mm','Z_mm']]+loop[:-1])
with open('interfaces.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow('ref face x z xmin xmax zmin zmax'.split())
 for p in sorted(b.GetFootprints(),key=lambda i:i.GetReference()):
  if p.GetReference() not in ['J1','J2','J3','SW1','SW2','SW3','U1','U2','U3','U4','L1']:continue
  t=[project(v) for i in p.GraphicalItems() if i.GetLayer() in (k.F_Fab,k.B_Fab) and hasattr(i,'GetStart') and not isinstance(i,k.PCB_TEXT) for v in [i.GetStart(),i.GetEnd()] if v.x]
  if not t:t=[project(i.GetPosition()) for i in p.Pads()]
  x,z=zip(*t)
  w.writerow([p.GetReference(),b.GetLayerName(p.GetLayer()),*project(p.GetPosition()),min(x),max(x),min(z),max(z)])
with open('interfaces.csv') as f:data={x['ref']:x for x in csv.DictReader(f,delimiter=';')}
assert data['U4']['face']=='F.Cu' and b.FindFootprintByReference('U4').GetValue()=='ESP32-S3-WROOM-1-N16R8'
assert [float(data['SW'+str(j)]['x']) for j in [1,2,3]]==[40,33,26]
