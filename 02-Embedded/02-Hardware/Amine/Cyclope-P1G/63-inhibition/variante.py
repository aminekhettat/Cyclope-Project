from pathlib import Path
import pcbnew as k,shutil,sys,json,subprocess
d=Path("KiCad")
orig=Path('../62-marges/KiCad/Marge')
shutil.copytree(orig,d/'Double',dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
p=d/'Double/Principal.kicad_pcb'
b=k.LoadBoard(str(p));cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
import re,uuid
def ref(n):return b.FindFootprintByReference(n)
def pad(n,i):return ref(n).FindPadByNumber(str(i))
def xy(x,y):return k.VECTOR2I(round(x*1e6),round(y*1e6))
def pt(t):return tuple(k.ToMM(t.GetStart()))
for z in p.parent.glob('*.kicad_sch'):
 z.write_text(z.read_text().replace('P1G-62','P1G-63').replace('Révision 62','Révision 63'))
sch=p.parent/'F02.kicad_sch'
s=sch.read_text()
def change(txt):return txt.replace('R101','R125').replace('"10k"','"5k1"').replace('C25744','C25905').replace('0402WGF1002TCE','0402WGF5101TCE')
lib=p.parent/'GEN3.kicad_sym'
a=lib.read_text();line=next(x for x in a.splitlines() if x.startswith('(symbol "R101"'))
lib.write_text(a.replace(line,line+'\n'+change(line)))
template=next(x for x in s.splitlines() if x.startswith('(symbol "GEN3:R101"'))
block='\n'.join(s.splitlines()[189:194])
assert 'R101' in block
part=re.sub(r'\(uuid "([^"]+)"',lambda m:'(uuid "'+str(uuid.uuid5(uuid.NAMESPACE_URL,'Cyclope/63/R125/'+m[1]))+'"',change(block))
part=re.sub(r'\((xy|at) ([\d.]+) ([\d.]+)',lambda m:'('+m[1]+' '+m[2]+' '+str(round(float(m[3])+90.17,3)),part)
sch.write_text(s.replace(template,template+'\n'+change(template)).replace(block,block+'\n'+part))
ident=re.search(r'\(symbol\(lib_id .*?\(uuid "([^"]+)"',part)[1]
f=k.FootprintLoad('/usr/share/kicad/footprints/Resistor_SMD.pretty','R_0402_1005Metric')
b.Add(f);f.SetReference('R125');f.Flip(f.GetPosition(),False);f.SetOrientationDegrees(-90)
f.SetFPID(ref('R101').GetFPID());f.Reference().SetVisible(False);f.SetValue('5k1')
f.SetPath(k.KIID_PATH(ref('R101').GetPath().AsString().rsplit('/',1)[0]+'/'+ident))
f.SetSheetfile('F02.kicad_sch');f.SetSheetname(ref('R101').GetSheetname())
for j in ('1','2'):f.FindPadByNumber(j).SetNet(pad('R101',j).GetNet())
f.SetPosition(xy(115.1,70.45))
for t in list(b.GetTracks()):
 if t.GetLayer()==k.In5_Cu and t.GetNetname().endswith('/CE_N'):b.Delete(t)
nets={str(n).split('/')[-1]:b.FindNet(str(n)) for n in b.GetNetsByName().keys()}
def route(n,z,points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(z);t.SetWidth(180000 if n=="GND" else 100000);t.SetNet(nets[n]);t.SetStart(xy(*a));t.SetEnd(xy(*c));b.Add(t)
def via(n,a):
 t=k.PCB_VIA(b);t.SetPosition(xy(*a));t.SetNet(nets[n]);t.SetWidth(300000);t.SetDrill(150000);b.Add(t)
for t in list(b.GetTracks()):
 if t.GetLayer()==k.F_Cu and t.GetNetname()=="GND" and tuple(k.ToMM(t.GetEnd()))==(114.1,69.35):b.Delete(t)
route("GND",k.F_Cu,[(114.95,70.2),(114.95,69.75),(114.55,69.35),(114.1,69.35)])
for line in Path('liaisons.txt').read_text().splitlines():
 typ,n,*nums=line.split()
 def loc(x,y):return (114.15,69.825) if (x,y)==(702,136) else (round(79+.05*x,3),round(63+.05*y,3))
 if typ=='V':via(n,loc(*map(int,nums)))
 else:
  z,x,y,u,v,w=map(int,nums)
  assert typ=='T' and w==100
  route(n,[k.F_Cu,k.B_Cu,k.In4_Cu,k.In2_Cu,k.In5_Cu][z],[loc(x,y),loc(u,v)])
k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
