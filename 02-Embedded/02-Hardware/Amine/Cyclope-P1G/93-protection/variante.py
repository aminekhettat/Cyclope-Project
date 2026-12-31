"""Repartir du lot 90 et conserver le routage hors de la zone de U2."""
from pathlib import Path
exec(Path('schema.py').read_text())
import pcbnew as k
p=d/'Principal.kicad_pcb'
b=k.LoadBoard(str(p));cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
def ref(n):return b.FindFootprintByReference(n)
def xy(x,y):return k.VECTOR2I(round(x*1e6),round(y*1e6))
def pt(v):return tuple(round(a,4) for a in k.ToMM(v))
nets={str(n).split('/')[-1]:b.FindNet(str(n)) for n in b.GetNetsByName().keys()}
for n in ['BAT_MON','unconnected-(U2-NC-Pad3)','unconnected-(U2-FAULT_N-Pad4)']:
 a=k.NETINFO_ITEM(b,n);b.Add(a);nets[n]=a
deleted=[ref(r) for r in remove]
for part in deleted:b.Remove(part)
for r in ['R3','C36']:ref(r).SetValue(new[r][0])
def pose(r,x,y,o):
 fp=ref(r);fp.SetPosition(xy(x,y));fp.SetOrientationDegrees(o)
def create(r,name,folder,fpname,names,x,y,o):
 par=ref('R118' if r=='R126' else r)
 fp=k.FootprintLoad(str(folder),fpname);fp.SetFPID(k.LIB_ID(name,fpname))
 b.Add(fp);fp.SetReference(r);fp.SetValue('100k' if r=='R126' else new[r][0])
 fp.SetPath(par.GetPath() if r!='R126' else k.KIID_PATH(par.GetPath().AsString().rsplit('/',1)[0]+'/'+id126))
 fp.SetSheetfile(par.GetSheetfile());fp.SetSheetname(par.GetSheetname())
 fp.SetPosition(xy(x,y));fp.Flip(fp.GetPosition(),k.FLIP_DIRECTION_TOP_BOTTOM)
 fp.SetOrientationDegrees(o);fp.Reference().SetVisible(False);fp.Value().SetVisible(False)
 for j,n in enumerate(names,1):
  pad=fp.FindPadByNumber(str(j));pad.SetNet(nets[n])
 if r!='R126':deleted.append(par);b.Remove(par)
base=Path('/usr/share/kicad/footprints')
create('U2','Cyclope',lib.resolve(),'DSG0008A',['USB5','GND','unconnected-(U2-NC-Pad3)','unconnected-(U2-FAULT_N-Pad4)','GND','BAT_MON','USB_ILIM','VBUS','GND'],109.9,68.35,180)
create('R126','Resistor_SMD',base/'Resistor_SMD.pretty','R_0402_1005Metric',['BAT','BAT_MON'],107.42,69.04,180)
create('C37','Capacitor_SMD',base/'Capacitor_SMD.pretty','C_0603_1608Metric',['VBUS','GND'],109.285,66.23,0)
pose('R3',107.31,67.59,90)
for t in list(b.GetTracks()):
 n=t.GetNetname().split('/')[-1]
 x,y=pt(t.GetStart());z=t.GetLayer()
 if (n in ['UV','OV','DVDT','USB_ILIM'] or (n=='USB5' and (x<110 or (x==112.15 and isinstance(t,k.PCB_VIA)) or (z==12 and (x,y)==(112.15,67.05)))) or (n=='GND' and z==2 and (x,y) in [(108.4,68.6),(107.95,68.6),(107.3,67.95),(107.25,66.05),(111.2,68.85),(111.2,65.8),(111.2,65.65),(110.95,65.4)]) or (n=='VBUS' and (x,y)==(109.05,68.25) and isinstance(t,k.PCB_VIA))):
  deleted.append(t);b.Remove(t)
def route(n,z,w,points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(z);t.SetWidth(round(w*1e6));t.SetNet(nets[n]);t.SetStart(xy(*a));t.SetEnd(xy(*c));b.Add(t)
def via(n,x,y):
 t=k.PCB_VIA(b);t.SetPosition(xy(x,y));t.SetWidth(300000);t.SetDrill(150000);t.SetLayerPair(0,2);t.SetNet(nets[n]);b.Add(t)
for t in list(b.GetTracks()):
 if t.GetNetname()=="CHG_N" and t.GetLayer()==6:
  for loc,move in [(t.GetStart,t.SetStart),(t.GetEnd,t.SetEnd)]:
   if pt(loc())==(111.15,65.9):move(xy(111.49,65.9))
   if pt(loc())==(110.5,65.25):move(xy(110.84,65.25))
 if t.GetNetname().endswith("/BQ_ILIM"):
  for loc,move in [(t.GetStart,t.SetStart),(t.GetEnd,t.SetEnd)]:
   if pt(loc())==(110.6,65.85) and isinstance(t,k.PCB_VIA):move(xy(110.84,65.78))
exec(Path('routes.py').read_text())
k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
