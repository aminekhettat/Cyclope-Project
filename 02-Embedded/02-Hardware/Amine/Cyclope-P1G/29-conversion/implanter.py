"""Tracé explicite des deux boucles de conversion du TPS63802."""
from pathlib import Path
import pcbnew as k,subprocess,shutil,csv
D=Path('KiCad');shutil.copytree('../28-placement/KiCad',D,dirs_exist_ok=True,ignore=shutil.ignore_patterns('*.kicad_prl'))
path=str(D/'Principal.kicad_pcb')
b=k.LoadBoard(path);old=k.LoadBoard('../16-paire/KiCad/P1A.kicad_pcb')
F={f.GetReference():f for f in b.GetFootprints()}
def move(r,x,y,a):
 f=F[r];f.SetPosition(k.VECTOR2I_MM(x,y));f.SetOrientationDegrees(a)
def pad(r,i):return F[r].FindPadByNumber(str(i))
def xy(r,i):return k.ToMM(pad(r,i).GetPosition())
def line(net,w,*points):
 for a,c in zip(points,points[1:]):
  t=k.PCB_TRACK(b);t.SetLayer(k.F_Cu);t.SetWidth(round(w*1e6));t.SetNet(net)
  t.SetStart(k.VECTOR2I_MM(*a));t.SetEnd(k.VECTOR2I_MM(*c));b.Add(t)
def via(n,x,y):
 v=k.PCB_VIA(b);v.SetPosition(k.VECTOR2I_MM(x,y));v.SetWidth(400000);v.SetDrill(200000);v.SetNet(b.FindNet(n));b.Add(v)
for z in old.Zones():
 if z.GetNetname() not in ('GND','V33'):continue
 clone=z.Duplicate();clone.SetNet(b.FindNet(z.GetNetname()));b.Add(clone)
move('C41',111.95,77.24,-90)
move('R41',110.56,76.76,180)
move('R10',111.79,79.4,-90)
move('R9',112.33,80.86,180)
move('C8',114.36,80.75,180)
move('R108',109.1,74.3,180)
move('C7',113.6,75.2,180)
for i,j in [(9,1),(7,2)]:
 x,y=xy('U3',i);u,v=xy('L1',j)
 line(pad('U3',i).GetNet(),.26,(x,y),(115.48,y))
 line(pad('U3',i).GetNet(),.32,(115.48,y),(115.48+abs(v-y),v),(u,v))
line(pad('U3',4).GetNet(),.15,xy('U3',4), (112.18,78.5),xy('R10',1))
line(pad('U3',4).GetNet(),.15,(112.37,78.5),(112.37,80.31),xy('R9',2))
en=pad('U3',1).GetNet()
line(en,.16,xy('U3',1),(112.19,77),xy('C41',1),(111.82,76.76),xy('R41',1))
line(b.FindNet('SYS'),.28,xy('U3',10),(114.66,76.35))
line(b.FindNet('SYS'),.5,(114.66,76.35),(114.08,75.77),xy('C7',1),(114.08,73.59),xy('C5',1))
line(b.FindNet('V33'),.28,xy('U3',6),(114.66,79.65))
line(b.FindNet('V33'),.38,(114.66,79.65),(114.84,79.83),xy('C8',1))
line(b.FindNet('V33'),.42,(114.84,79.83),(115.59,79.83),xy('C9',1))
line(b.FindNet('V33'),.2,xy('R9',1),(112.94,80.76),(112.94,80.08));via('V33',112.94,80.08)
line(b.FindNet('GND'),.22,xy('U3',2),xy('U3',3))
line(b.FindNet('GND'),.24,xy('U3',3),(112.23,78.0),xy('C41',2))
line(b.FindNet('GND'),.2,xy('R41',2),(109.41,77.4),(109.13,77.4))
for r,i,x,y,w in [('C41',2,111.32,77.72,.22),('R10',2,111.19,80.14,.2),('C8',2,113.88,80.05,.22),('C9',2,118.08,79.2,.34),('C7',2,113.12,75.99,.28),('C5',2,111.07,73.12,.36),('C10',2,109.13,77.4,.34),('U3',8,115.36,78,.2),('C9',1,115.4,79.83,.34),('C10',1,110.36,80.65,.32)]:
 net=pad(r,i).GetNet()
 line(net,w,xy(r,i),(x,y));via(net.GetNetname(),x,y)
filler=k.ZONE_FILLER(b);filler.Fill(b.Zones());del filler
k.SaveBoard(path,b)
shutil.copy('../28-placement/KiCad/Principal.kicad_pro',D)
subprocess.run(['kicad-cli','pcb','drc','--all-track-errors','--schematic-parity','-o','drc.rpt',path],check=True)
