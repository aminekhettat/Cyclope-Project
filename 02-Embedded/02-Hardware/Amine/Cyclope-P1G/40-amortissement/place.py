import pcbnew as k,sys,shapely as sh
from pathlib import Path
src=Path('../39-commandes/KiCad/Synchro/Principal.kicad_pcb')
from schema import adapter
import shutil
p=Path(sys.argv[1])/'Principal.kicad_pcb'
shutil.copytree(src.parent,p.parent,dirs_exist_ok=True)
ids=adapter(p.parent/'F07.kicad_sch')
b=k.LoadBoard(str(src))
for t in list(b.GetTracks()):
 if t.GetNetname().split("/")[-1] in ["PCLK","HREF","VSYNC","PRE","EANA","AVDD"]:b.Delete(t);continue

 if t.GetNetname().split("/")[-1]=="BAT_SDA" and k.ToMM(t.GetStart())==(97.9,78.45) and k.ToMM(t.GetEnd())==(95.65,80.7):b.Delete(t)
def xy(x,y):return k.VECTOR2I(round(x*1e6),round(y*1e6))
def ref(n):return b.FindFootprintByReference(n)
for i in range(3):
 f=k.FootprintLoad('/usr/share/kicad/footprints/Resistor_SMD.pretty','R_0402_1005Metric');b.Add(f);f.SetReference('R'+str(315+i))
 f.Flip(f.GetPosition(),False)
 f.SetOrientationDegrees(0)
 f.SetFPID(ref('R19').GetFPID())
 f.Reference().SetVisible(False);f.SetValue('22')
 n=['PCLK','VSYNC','HREF'][i];net=k.NETINFO_ITEM(b,'SRC_'+n);b.Add(net)
 f.SetPath(k.KIID_PATH(ref('R314').GetPath().AsString().rsplit('/',1)[0]+'/'+ids[i]))
 f.SetSheetfile('F07.kicad_sch');f.SetSheetname(ref('R314').GetSheetname())
 ref('U302').FindPadByNumber(str(2+i)).SetNet(net)
 f.FindPadByNumber('1').SetNet(net);f.FindPadByNumber('2').SetNet(b.FindNet(n))
 f.SetPosition(xy(91.38 if i==0 else 91.30,74.65+i*.97))
for n,x,y in [('C205',91.39,77.57),('U203',94.39,76.1),('C206',96.94,77.06),('C203',96.94,75.16)]:
 ref(n).SetPosition(xy(x,y))
ref('C203').SetOrientationDegrees(90)
ref('C205').SetOrientationDegrees(180)
for n,x,y in [('TP15',96.44,78.69),('TP5',96.44,79.68),('TP12',107.1,70.6)]:ref(n).SetPosition(xy(x,y))
for t in list(b.GetTracks()):
 x,y=k.ToMM(t.GetStart());n=t.GetNetname().split('/')[-1]
 if t.GetLayer()!=k.B_Cu and not isinstance(t,k.PCB_VIA):continue
 if (n=='GND' and ((95.5<x<97.3 and 74<y<80.46) or (89.5<x<90.5 and 74.6<y<75) or 91.9<x<93 and y==76)) or (n=='BAT' and 96.6<x<97 and 76<=y<=77) or (n=='V33' and 96.8<x<97.6 and 77.8<y<78) or n=='MCLK_ESP':b.Delete(t)
for t in list(b.GetTracks()):
 if t.GetNetname()=='MCLK_ESP':b.Delete(t)
lib=p.parent/"Cyclope.pretty/Mesure06.kicad_mod"
lib.with_name("Sonde06.kicad_mod").write_text(lib.read_text().replace("Mesure06","Sonde06").replace(".57",".45"))
for a in ["TP5","TP15"]:
 f=ref(a);f.SetFPID(k.LIB_ID("Cyclope","Sonde06"))
 for i in f.GraphicalItems():i.SetEnd(i.GetStart()+xy(.45,0))
 page=p.parent/("F04.kicad_sch" if a=="TP5" else "F08.kicad_sch")
 page.write_text("\n".join(l.replace("Mesure06","Sonde06") if "GEN3:"+a+chr(34) in l else l for l in page.read_text().split("\n")))
b.BuildConnectivity();fill=k.ZONE_FILLER(b);fill.Fill(b.Zones());del fill
p.with_suffix('.kicad_pro').write_bytes(src.with_suffix('.kicad_pro').read_bytes())
k.SaveBoard(str(p),b)
