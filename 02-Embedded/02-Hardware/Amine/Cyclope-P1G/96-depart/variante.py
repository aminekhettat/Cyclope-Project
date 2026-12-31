exec(open('schema.py').read())
import pcbnew as k
lib=d/'Cyclope.pretty'
with (lib/'YZP0006.kicad_mod').open('w') as f:
 print('''(footprint "YZP0006" (version 20241229)(generator "pcbnew")(layer "F.Cu")
(descr "TI 4219524/A 06/2014 YZP0006 NSMD")(attr smd)
(property "Reference" "REF**" (at 0 -2)(layer "F.SilkS")(hide yes)(effects(font(size 0.6 0.6)(thickness 0.1))))
(property "Value" "TPS22946" (at 0 2)(layer "F.Fab")(hide yes)(effects(font(size 0.6 0.6)(thickness 0.1))))
(fp_rect(start -0.62 -0.87)(end 0.62 0.87)(stroke(width 0.05)(type default))(fill none)(layer "F.CrtYd"))
(fp_rect(start -0.459 -0.709)(end 0.459 0.709)(stroke(width 0.05)(type default))(fill none)(layer "F.Fab"))
(fp_line(start -0.459 -0.4)(end -0.15 -0.709)(stroke(width 0.06)(type default))(layer "F.Fab"))''',file=f)
 for pin in pins:
  x=-.25 if pin[1]=='1' else .25;y=.5*('ABC'.index(pin[0])-1)
  print(f'(pad "{pin}" smd circle(at {x} {y})(size 0.225 0.225)(layers "F.Cu" "F.Mask")(solder_mask_margin 0.05))',file=f)
  print(f'(pad "" smd roundrect(at {x} {y})(size 0.25 0.25)(layers "F.Paste")(roundrect_rratio 0.2))',file=f)
 print(')',file=f)
p=d/'Principal.kicad_pcb'
b=k.LoadBoard(str(p));cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
def ref(n):return b.FindFootprintByReference(n)
def xy(x,y):return k.VECTOR2I(round(x*1e6),round(y*1e6))
def pt(v):return tuple(round(a,4) for a in k.ToMM(v))
nets={str(n).split('/')[-1]:b.FindNet(str(n)) for n in b.GetNetsByName().keys()}
for n in ['SYS_V','unconnected-(U10-OC-PadC1)','unconnected-(U10-CL-PadB2)']:
 a=k.NETINFO_ITEM(b,n);b.Add(a);nets[n]=a
def create(r,folder,x,y,o):
 par=ref('C7');name,fpname=info[r][1].split(':')
 fp=k.FootprintLoad(str(folder),fpname);fp.SetFPID(k.LIB_ID(name,fpname))
 b.Add(fp);fp.SetReference(r);fp.SetValue(info[r][0])
 fp.SetPath(k.KIID_PATH(par.GetPath().AsString().rsplit('/',1)[0]+'/'+uid(r)))
 fp.SetSheetfile(par.GetSheetfile());fp.SetSheetname(par.GetSheetname())
 fp.SetPosition(xy(x,y));fp.SetOrientationDegrees(o);fp.Reference().SetVisible(False);fp.Value().SetVisible(False)
 for pad in fp.Pads():
  j=pad.GetNumber()
  if not j:continue
  if r=='C44':n='SYS' if j=='1' else 'GND'
  else:
   label,kind,n=pins[j]
   if n=='NC':n=f'unconnected-(U10-{label}-Pad{j})'
  pad.SetNet(nets[n])
  print(r,j,n,pt(pad.GetPosition()))
create('U10',lib.resolve(),108.41,64.375,0)
create('C44','/usr/share/kicad/footprints/Capacitor_SMD.pretty',110.2,63.84,0)
ref('J4').FindPadByNumber("1").SetNet(nets['SYS_V'])
for t in list(b.GetTracks()):
 if t.GetNetname()!='SYS':continue
 start=pt(t.GetStart())
 if t.GetLayer()==0 and start==(104.45,63.9) and not isinstance(t,k.PCB_VIA):b.Remove(t)
 elif start in [(104.45,63.9),(105.2,63.9),(105.8,64.35),(105.65,64.35)]:t.SetNet(nets['SYS_V'])
def route(n,z,w,points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(z);t.SetWidth(round(w*1e6));t.SetNet(nets[n]);t.SetStart(xy(*a));t.SetEnd(xy(*c));b.Add(t)
def via(n,x,y):
 t=k.PCB_VIA(b);t.SetPosition(xy(x,y));t.SetWidth(300000);t.SetDrill(150000);t.SetLayerPair(0,2);t.SetNet(nets[n]);b.Add(t)
exec(Path('routes.py').read_text())
k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
