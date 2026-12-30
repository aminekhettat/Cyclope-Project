from lecture import b,k,xy
import shutil,subprocess
shutil.copytree('../07-usb/KiCad','KiCad',dirs_exist_ok=True)
tracks=list(b.GetTracks())
for t in tracks:
 if t.GetNetname() in ['DP','DM']:b.Remove(t)
def route(n,pts,layer=k.F_Cu):
 for p,q in zip(pts,pts[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(layer);t.SetWidth(130000);t.SetNet(b.FindNet(n))
  t.SetStart(k.VECTOR2I_MM(*p));t.SetEnd(k.VECTOR2I_MM(*q));b.Add(t)
exec(open("entree.py").read())
route('DM',[(86.51,76),(87,76.49),(87,77.45),(87.4,77.85),(87.4,79.4),(87.7,79.7),(89.25,79.7)])
route('DP',[(86.51,77),(86.51,77.5),(87,77.99),(87,79.5),(88.1,80.6),(88.9,80.6),(89.25,80.95)])
filler=k.ZONE_FILLER(b)
filler.Fill(b.Zones())
del filler
file='KiCad/P1A.kicad_pcb'
k.SaveBoard(file,b)
subprocess.run(['kicad-cli','pcb','drc','--all-track-errors','--schematic-parity','--exit-code-violations','-o','drc.rpt',file],check=True)
