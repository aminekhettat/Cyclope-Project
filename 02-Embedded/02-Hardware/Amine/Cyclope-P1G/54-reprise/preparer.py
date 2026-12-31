from pathlib import Path
import pcbnew as k,shutil,sys,json,subprocess
d=Path(sys.argv[1])
orig=Path('../52-retours/KiCad/Separes')
shutil.copytree(orig,d/'KiCad',dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
p=d/'KiCad/Principal.kicad_pcb'
b=k.LoadBoard(str(p));cfg=p.with_suffix('.kicad_pro');raw=cfg.read_bytes()
import re,uuid
def ref(n):return b.FindFootprintByReference(n)
def pad(n,i):return ref(n).FindPadByNumber(str(i))
def xy(x,y):return k.VECTOR2I(round(x*1e6),round(y*1e6))
def pt(t):return tuple(k.ToMM(t.GetStart()))
for f in [*p.parent.glob('*.kicad_sch'),p.parent/'GEN3.kicad_sym']:
 s=f.read_text().replace('P1G-52B','P1G-54').replace('Révision 52B','Révision 54')
 f.write_text(s.replace('34k8 0.1%','39k2 0.1%').replace('C852732','C723512').replace('RT0402BRD0734K8L','RT0402BRD0739K2L'))
ref('R17').SetValue('39k2 0.1%')
sch=p.parent/'F02.kicad_sch'
s=sch.read_text()
for pos in ['116.84 168.91','237.49 106.68','276.86 223.52']:
 before='(global_label "VBUS"(shape bidirectional)(at '+pos
 assert before in s
 s=s.replace(before,'(label "VCOMP"(at '+pos)
net=k.NETINFO_ITEM(b,pad('R117',2).GetNetname().rsplit('/',1)[0]+'/VCOMP')
b.Add(net)
for r,num in [('C106',1),('U103',8),('R117',1)]:pad(r,num).SetNet(net)
for t in list(b.GetTracks()):
 if t.GetNetname().endswith("USB5") and t.GetLayer()==k.B_Cu and pt(t) in [(107.,72.25),(107.5,71.75),(107.5,71.),(108.7,69.8)]:b.Delete(t);continue
 if t.GetNetname().endswith("ARM") and t.GetLayer()==k.B_Cu and pt(t)==(118.9,67.2):b.Delete(t);continue
 if t.GetNetname().endswith("ARM") and t.GetLayer()==k.B_Cu and pt(t)==(119.45,66.65):t.SetEnd(xy(118.95,67.15))
 if t.GetNetname()!='VBUS':continue
 x,y=pt(t)
 if t.GetLayer()==k.B_Cu and (x,y) in [(104.75,76.),(105.75,75.75),(105.,75.75)]:t.SetNet(net)
 elif (x,y)==(104.2,76.) and isinstance(t,k.PCB_VIA):t.SetNet(net)
 elif (x,y) in [(102.85,76.),(104.2,74.65),(104.2,76.)] and not isinstance(t,k.PCB_VIA):b.Delete(t)
 elif x>116 or t.GetLayer()==k.In4_Cu:b.Delete(t)
block='\n'.join(s.splitlines()[190:195])
template=next(l for l in s.splitlines() if l.startswith('(symbol "GEN3:R122"'))
assert 'R122' in block
for i,(r,val,coord) in enumerate([('R123','1k',(108.35,70.6)),('R124','5k1',(118.1,68.85))]):
 def change(t):
  t=t.replace('R122',r)
  return t if not i else t.replace('"1k"','"5k1"').replace('C11702','C25905').replace('0402WGF1001TCE','0402WGF5101TCE')
 part=block.replace('(label "BAS"','(label "VCOMP"') if i else block.replace('(label "BAS"','(global_label "VBUS"(shape bidirectional)').replace('(global_label "GND"(shape bidirectional)','(label "VCOMP"')
 part=re.sub(r'\(uuid "([^"]+)"',lambda m:'(uuid "'+str(uuid.uuid5(uuid.NAMESPACE_URL,'Cyclope/54/'+r+m[1]))+'"',part)
 part=re.sub(r'\((xy|at) ([\d.]+) ([\d.]+)',lambda m:'('+m[1]+' '+str(round(float(m[2])-240.03+80.01*i,3))+' '+str(round(float(m[3])+17.78,3)),part)
 lib=p.parent/'GEN3.kicad_sym'
 a=lib.read_text();line=next(x for x in a.splitlines() if x.startswith('(symbol "R122"'))
 lib.write_text(a.replace(line,line+'\n'+change(line)))
 s=s.replace(template,template+'\n'+change(template)).replace(block,block+'\n'+change(part))
 ident=re.search(r'\(symbol\(lib_id .*?\(uuid "([^"]+)"',part)[1]
 f=k.FootprintLoad('/usr/share/kicad/footprints/Resistor_SMD.pretty','R_0402_1005Metric')
 b.Add(f);f.SetReference(r);f.Flip(f.GetPosition(),False);f.SetOrientationDegrees(-90 if i else 0)
 f.SetFPID(ref('R122').GetFPID());f.Reference().SetVisible(False);f.SetValue(val)
 f.SetPath(k.KIID_PATH(ref('R122').GetPath().AsString().rsplit('/',1)[0]+'/'+ident))
 f.SetSheetfile('F02.kicad_sch');f.SetSheetname(ref('R122').GetSheetname())
 f.FindPadByNumber('1').SetNet(net if i else b.FindNet('VBUS'));f.FindPadByNumber('2').SetNet(b.FindNet('GND') if i else net)
 f.SetPosition(xy(*coord))
ref("TP10").SetPosition(xy(116.45,71.25))
ref("TP41").SetPosition(xy(118.95,67.30))
sch.write_text(s)
k.SaveBoard(str(p),b);cfg.write_bytes(raw)
# VCOMP est alimenté via R123. Déclaration locale de l'origine pour ERC.
power=Path('/usr/share/kicad/symbols/power.kicad_sym').read_text()
flag='(symbol "PWR_FLAG"'+power.split('(symbol "PWR_FLAG"',1)[1].split('\n\t)\n',1)[0]+'\n)'
assert flag.count('(')==flag.count(')')
lib.write_text(lib.read_text().rstrip()[:-1]+'\n'+flag+'\n)')
s=s.replace('(lib_symbols','(lib_symbols\n'+flag.replace('"PWR_FLAG"','"GEN3:PWR_FLAG"',1)+'\n',1)
path=re.search(r'\(path "([^"]+)"\(reference "R123"',s)[1]
s=s.rstrip()[:-1]+f'''
(symbol(lib_id "GEN3:PWR_FLAG")(at 59.69 259.08 0)(unit 1)(in_bom yes)(on_board yes)(uuid "1694e854-78b0-493e-8ee8-db9f19984b07")
(property "Reference" "#FLG054"(at 59.69 257.175 0)(effects(font(size 1.27 1.27))(hide yes)))
(property "Value" "PWR_FLAG"(at 59.69 255.27 0)(effects(font(size 1.27 1.27))))
(pin "1"(uuid "c0005011-0507-4715-99ae-e16f382dab54"))(instances(project "Principal"(path "{path}"(reference "#FLG054")(unit 1)))))
)'''
sch.write_text(s)
# Dégager l'étiquette de la pointe du drapeau sur le PDF.
s=s.replace('(label "VCOMP"(at 59.69 259.08 0)','(wire(pts(xy 59.69 259.08)(xy 64.77 259.08))(stroke(width 0)(type default))(uuid "3f462764-2441-476b-be7e-d9eff3c42de5"))\n(label "VCOMP"(at 64.77 259.08 0)')
sch.write_text(s)
