from pathlib import Path
import re,shutil,subprocess,csv,xml.etree.ElementTree as ET
import pcbnew as k
src=Path('../21-humidite/KiCad/Limite')
wd=Path('../73-veille/KiCad')
d=Path('KiCad')
shutil.copytree(src,d,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
def change(s):
 for i in range(1,5):
  for c in ('R','J'):
   s=re.sub(c+str(i)+r'(?=_F7|")',c+str(10+i),s)
 return s.replace('Veille','Touches').replace('b5062136-dc7b-5df7-99a0-3fb8f7a5fd7a','f6ea0886-a049-52cf-8a04-4fed1c2745e9')
(d/'F7.kicad_sym').write_text(change((wd/'F7.kicad_sym').read_text()))
(d/'sym-lib-table').write_text((src/'sym-lib-table').read_text().strip()[:-1]+(wd/'sym-lib-table').read_text().split('(version 7)')[1])
def split(s):
 a,b=s.split('(lib_symbols ');l,x=b.split(')\n(text "',1)
 return a,l,'(text "'+x.split('(sheet_instances')[0]
a,l,x=split((src/'Touches.kicad_sch').read_text())
_,m,y=split(change((wd/'Veille.kicad_sch').read_text()))
x=x.replace('Pas de liaison à une alimentation','Surveillance au verso')
x=re.sub(r'\(at 20 (19\d|20\d|218) 0\)',lambda z:'(at 300 '+str(int(z[1])-28)+' 0)',x)
y=re.sub(r'\((xy|at) ([\d.]+) ([\d.]+)',lambda z:'('+z[1]+' '+z[2]+' '+str(round(float(z[3])+160.02,3)),y)
y=y.replace('J1 = 3,3 V commuté     J2 = masse     J3 = générateur     J4 = entrée MR_N du verrou avec rappel R25','J11 = V33     J12 = masse     J13 = TP46     J14 = MR_N avec R25 sur le verrou')
y=y.replace('CYCLOPE   /   GEN 3     •     F7    SURVEILLANCE DU CALCULATEUR','F7    SURVEILLANCE DU CALCULATEUR AU VERSO')
a=a.replace('A3','A2').replace('P1G-21','P1G-77').replace('F8 • banc isolé','F7 et F8 • commandes et surveillance')
sch=d/'Touches.kicad_sch'
sch.write_text(a+'(lib_symbols '+l+'\n'+m+')\n'+x+'\n'+y+'(sheet_instances(path "/"(page "1"))))')
import uuid
def cap(t):
 return t.replace('C1_F7','C3_F7').replace('"C1"','"C3"').replace('100n','3n3 C0G').replace('CL05B104KO5NNNC','GRM1555C1H332JE01D').replace('"C1525"','"C1518207"').replace('"V33"','"WDI"')
for file in [sch,d/'F7.kicad_sym']:
 s=file.read_text()
 template=next(line for line in s.splitlines() if line.startswith('(symbol "') and 'C1_F7' in line)
 if file==sch:
  lines=s.splitlines()
  i=next(i for i,t in enumerate(lines) if t.startswith('(symbol(lib_id "F7:C1_F7"'))
  part='\n'.join(lines[i-4:i+1])
  new=re.sub(r'\(uuid "([^"]+)"',lambda m:'(uuid "'+str(uuid.uuid5(uuid.NAMESPACE_URL,'Cyclope/77/'+m[1]))+'"',cap(part))
  new=re.sub(r'\((xy|at) ([\d.]+) ([\d.]+)',lambda m:'('+m[1]+' '+str(round(float(m[2])+60.96,3))+' '+m[3],new)
  s=s.replace(part,part+'\n'+new)
 file.write_text(s.replace(template,template+'\n'+cap(template)))
for opts in [['erc','--exit-code-violations','-o','erc.rpt'],['export','pdf','-o','Touches.pdf'],['export','netlist','--format','kicadxml','-o','nets.xml']]:
 subprocess.run(['kicad-cli','sch',*opts,str(sch)],check=True)
Path('nets.xml').write_text(Path('nets.xml').read_text().replace(str(Path.cwd())+'/', ''))
root=ET.parse('nets.xml')
p=d/'Touches.kicad_pcb'
b=k.LoadBoard(str(p))
def pos(x,y):return k.VECTOR2I(k.FromMM(x),k.FromMM(y))
coords={'C3':(106.32,82.15),'U1':(108.8,84.15),'U2':(118.2,84.15),'R11':(104.32,82.15),'R12':(112.6,82.3),'C1':(108.14,81.7),'C2':(117.54,81.7),
 'J11':(101.55,81.3),'J12':(101.55,84),'J13':(104.45,84.15),'J14':(101.55,86.7)}
nets={};nodes={}
for n in root.findall('.//net'):
 name=n.get('name')
 z=b.FindNet(name)
 if not z:z=k.NETINFO_ITEM(b,name);b.Add(z)
 nets[name.lstrip('/')]=z
 for i in n.findall('node'):nodes[i.get('ref'),i.get('pin')]=z
for c in root.findall('.//comp'):
 r=c.get('ref')
 if r not in coords:continue
 lib,model=c.findtext('footprint').split(':')
 f=k.FootprintLoad('/usr/share/kicad/footprints/'+lib+'.pretty',model)
 f.SetFPID(k.LIB_ID(lib,model));f.SetReference(r);f.SetValue(c.findtext('value'))
 f.SetPosition(pos(*coords[r]))
 f.SetPath(k.KIID_PATH('/f6ea0886-a049-52cf-8a04-4fed1c2745e9/'+c.findtext('tstamps')))
 f.Reference().SetVisible(False);f.Value().SetVisible(False)
 b.Add(f);f.Flip(f.GetPosition(),r not in ['U1','U2'])
 for pad in f.Pads():
  pad.SetNet(nodes[r,pad.GetNumber()])
  print(r,pad.GetNumber(),pad.GetNetname(),k.ToMM(pad.GetPosition()))
def tr(n,*pts):
 for a,c in zip(pts,pts[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(k.B_Cu);t.SetNet(nets[n]);t.SetStart(pos(*a));t.SetEnd(pos(*c));t.SetWidth(200000);b.Add(t)
if Path('routes.py').exists():exec(Path('routes.py').read_text())
b.BuildConnectivity();k.ZONE_FILLER(b).Fill(b.Zones())
k.SaveBoard(str(p),b)
