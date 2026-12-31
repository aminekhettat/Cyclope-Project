from pathlib import Path
import pcbnew as k,shutil,sys,json,subprocess
d=Path("KiCad")
orig=Path('../72-reset/KiCad/Marge')
shutil.copytree(orig,d/'Marge',dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
p=d/'Marge/Principal.kicad_pcb'
b=k.LoadBoard(str(p));cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
import re,uuid
def ref(n):return b.FindFootprintByReference(n)
def pad(n,i):return ref(n).FindPadByNumber(str(i))
def xy(x,y):return k.VECTOR2I(round(x*1e6),round(y*1e6))
def pt(t):return tuple(k.ToMM(t.GetStart()))
for z in p.parent.glob('*.kicad_sch'):
 z.write_text(z.read_text().replace('P1G-72','P1G-76').replace('Révision 72','Révision 76'))
sch=p.parent/'F05.kicad_sch'
s=sch.read_text()
lib=p.parent/'GEN3.kicad_sym'
for old,new,start,end,dx,dy in [('R23','R404',35,40,-205.74,80.01),('TP21','TP46',17,20,161.29,80.01)]:
 def change(t):
  t=t.replace(old,new)
  if old=='R23':return t.replace('Resistor_SMD:R_0402_1005Metric','Cyclope:R0402_WDI').replace('1k5','68').replace('C25867','C25131').replace('0402WGF1501TCE','0402WGF680JTCE').replace('LED_A','WDI')
  return t.replace('LED_CMD','WDI').replace('global_label "WDI"(shape bidirectional)','label "WDI"').replace('justify right bottom','justify right bottom')
 a=lib.read_text();line=next(x for x in a.splitlines() if x.startswith('(symbol "'+old+'"'))
 lib.write_text(a.replace(line,line+'\n'+change(line)))
 template=line.replace('(symbol "','(symbol "GEN3:',1);assert template in s
 block='\n'.join(s.splitlines()[start:end]);assert old in block
 part=re.sub(r'\(uuid "([^"]+)"',lambda m:'(uuid "'+str(uuid.uuid5(uuid.NAMESPACE_URL,'Cyclope/76/'+m[1]))+'"',change(block))
 part=re.sub(r'\((xy|at) ([\d.]+) ([\d.]+)',lambda m:'('+m[1]+' '+str(round(float(m[2])+dx,3))+' '+str(round(float(m[3])+dy,3)),part)
 sch.write_text(sch.read_text().replace(template,template+'\n'+change(template)).replace(block,block+'\n'+part))
 ident=re.search(r'\(symbol\(lib_id .*?\(uuid "([^"]+)"',part)[1]
 if old=='R23':
  n=k.NETINFO_ITEM(b,'/05  Commandes et retours/WDI');b.Add(n)
  dest=p.parent/'Cyclope.pretty'
  fp=Path('/usr/share/kicad/footprints/Resistor_SMD.pretty/R_0402_1005Metric.kicad_mod').read_text()
  fp=re.sub(r'(?ms)^\t\(fp_line\n(?:(?!^\t\)\n).)*?\(layer "F.SilkS"\).*?^\t\)\n','',fp)
  (dest/'R0402_WDI.kicad_mod').write_text(fp.replace('R_0402_1005Metric','R0402_WDI',1))
  f=k.FootprintLoad(str(dest),'R0402_WDI')
  f.SetFPID(k.LIB_ID('Cyclope','R0402_WDI'))
  b.Add(f);f.SetOrientationDegrees(90);f.SetValue('68')
  f.FindPadByNumber('1').SetNet(pad(old,1).GetNet())
  f.FindPadByNumber('2').SetNet(n);f.SetPosition(xy(109.745,75.02))
 else:
  f=ref(old).Duplicate();b.Add(f);f.Flip(f.GetPosition(),False);f.SetValue('WDI');f.SetPosition(xy(108.65,73.90))
  f.FindPadByNumber('1').SetNet(n)
 f.Reference().SetVisible(False);f.SetReference(new)
 f.SetPath(k.KIID_PATH(ref(old).GetPath().AsString().rsplit('/',1)[0]+'/'+ident))
 f.SetSheetfile('F05.kicad_sch');f.SetSheetname(ref(old).GetSheetname())
nets={str(n).split('/')[-1]:b.FindNet(str(n)) for n in b.GetNetsByName().keys()}
def route(n,z,points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(z);t.SetWidth(100000);t.SetNet(nets[n]);t.SetStart(xy(*a));t.SetEnd(xy(*c));b.Add(t)
def via(n,a):
 t=k.PCB_VIA(b);t.SetPosition(xy(*a));t.SetNet(nets[n]);t.SetWidth(300000);t.SetDrill(150000);b.Add(t)
route('WDI',k.F_Cu,[(109.745,74.51),(109.135,73.90),(108.65,73.90)])
for t in list(b.GetTracks()):
 if t.GetLayer()==0 and t.GetNetname()=='GND' and pt(t) in [(108.3,74.98),(108.95,75.63)]:b.Delete(t)
route('GND',0,[(108.3,74.95),(107.99,74.64),(107.99,73.71),(108.22,73.48),(108.405,73.48),(108.785,73.1),(108.9,73.1)])
for item in list(ref('R404').GraphicalItems()):
 if item.GetLayer()==k.F_SilkS:ref('R404').Remove(item)
route('LED_CMD',0,[(106.75,75.85),(107.14,75.46),(108.73,75.46),(108.8,75.53),(109.745,75.53)])
k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
