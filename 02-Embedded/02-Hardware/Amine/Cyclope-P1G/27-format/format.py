"""Reprendre l'interface isolée, tester la variante TI RJW0024A et ses plages."""
from pathlib import Path
import shutil,csv,subprocess,sys,pcbnew as k
source=Path('../19-catalogue/substitution.py').read_text()
exec(source[:source.index('exec(script)')])
def decaler(x):return ' '.join(x.split()[1:]+x.split()[:1])
script=script.replace('Package_SO:TSSOP-24_4.4x7.8mm_P0.65mm','Cyclope:RJW0024A').replace('C882718','C2859949').replace('SN74AXC8T245PWR','SN74AXC8T245RJWR').replace("48.26,conn,names,'vi'+'b'*8+'ivv'+'b'*8+'ivv'","48.26,decaler(conn),decaler(names),'i'+'b'*8+'ivv'+'b'*8+'ivvv'").replace('P1G-19','P1G-27').replace('Banc isolé sans nappe','RJW 24   •   Banc isolé')
s='(footprint "RJW0024A"(version 20240108)(generator "pcbnew")(layer "F.Cu")(attr smd)(solder_mask_margin 0.04)'
pts=[(-1.45,-2.45),(1.45,-2.45),(1.45,2.45),(-1.45,2.45),(-1.45,-2.45)]
for (x,y),(u,v) in zip(pts,pts[1:]):
 s+=f'(fp_line(start {x} {y})(end {u} {v})(stroke(width .05)(type default))(layer "F.CrtYd"))'
s+='(fp_rect(start -1 -2)(end 1 2)(stroke(width .1)(type default))(fill none)(layer "F.Fab"))'
s+='(fp_circle(center -1.02 -2.22)(end -.92 -2.22)(stroke(width .1)(type default))(fill solid)(layer "F.SilkS"))'
for i in range(1,25):
 if i in (11,12,23,24):
  x=-.2 if i in (11,24) else .2;y=1.825 if i<13 else -1.825;w=.2;h=.75
 else:
  j=i if i<11 else 23-i
  w=.7 if j in (1,2,9,10) else 1
  x=(1.2-w/2)*(-1 if i<=10 else 1);y=round((j-5.5)*.4,3);h=.2
 s+=f'(pad "{i}" smd roundrect(at {x} {y})(size {w} {h})(layers "F.Cu" "F.Mask" "F.Paste")(roundrect_rratio .25))'
(folder/'RJW0024A.kicad_mod').write_text(s+')')
exec(script)
import xml.etree.ElementTree as ET
def nets(sch):
 root=ET.fromstring(subprocess.check_output(['kicad-cli','sch','export','netlist','--format','kicadxml','-o','/dev/stdout',sch]))
 return {(p.get('ref'),int(p.get('pin'))):v.get('name') for v in root.findall('.//net') if 'unconnected-' not in v.get('name') for p in v.findall('node')}
pw=nets('../19-catalogue/KiCad/Interface.kicad_sch')
rjw=nets('KiCad/Interface.kicad_sch')
assert len(pw)==len(rjw)
for (r,i),v in pw.items():assert rjw[r,(i-2)%24+1 if r in ('U1','U2') else i]==v
shutil.copy('../19-catalogue/KiCad/Plages.kicad_pro',base)
b=k.BOARD();b.SetCopperLayerCount(4)
f=k.FootprintLoad(str(folder.resolve()),'RJW0024A');f.SetPosition(k.VECTOR2I_MM(100,80));f.SetReference('U1');f.SetValue('SN74AXC8T245RJWR');f.SetFPID(k.LIB_ID('Cyclope','RJW0024A'));b.Add(f)
for obj in [f.Reference(),f.Value()]:obj.SetVisible(False)
with open('plages.csv','w') as stream:
 w=csv.writer(stream,delimiter=';');w.writerow(['n','x','y','dx','dy','U1','U2'])
 for pad in f.Pads():
  i=int(pad.GetNumber());pos=pad.GetPosition()
  x,y=round(k.ToMM(pos.x)-100,4),round(k.ToMM(pos.y)-80,4)
  dx,dy=k.ToMM(pad.GetSize())
  assert abs(x)==.2 and abs(y)==1.825 and (dx,dy)==(.2,.75) if i in (11,12,23,24) else abs(abs(x)+dx/2-1.2)<1e-6 and dy==.2
  w.writerow([i,x,y,dx,dy,rjw['U1',i],rjw.get(('U2',i),'NC')])
edge=k.PCB_SHAPE(b);edge.SetLayer(k.Edge_Cuts);edge.SetShape(k.SHAPE_T_RECT);edge.SetStart(k.VECTOR2I_MM(96,76));edge.SetEnd(k.VECTOR2I_MM(104,84));edge.SetWidth(50000);b.Add(edge)
k.SaveBoard('KiCad/Plages.kicad_pcb',b)
subprocess.run(['kicad-cli','pcb','drc','--all-track-errors','--exit-code-violations','-o','drc.rpt','KiCad/Plages.kicad_pcb'],check=True)
board=k.LoadBoard('KiCad/Plages.kicad_pcb');f=board.GetFootprints()[0]
assert abs(f.GetCourtyard(0).Area()/1e12-14.1321)<.001
print('Aire',f.GetCourtyard(0).Area()/1e12)
sys.path.insert(0,'../05-verrou')
from resultats import lire
a=lire('front27',144)
with open('front.csv','w') as file:
 w=csv.DictWriter(file,a[0],delimiter=';');w.writeheader();w.writerows(a)
for r in [0,22,33,47]:
 v=[x for x in a if int(x['rs'])==r]
 print(r,max(x['high'] for x in v),min(x['low'] for x in v),max(x['cross'] for x in v),max(x['retard'] for x in v),sum(x['high']>3.6 or x['low']<-.3 for x in v))
