"""Affectation de la géométrie Samsung 1005 sur C110 uniquement."""
from base import *
import re
old='C_0402_1005Metric_H244';new='C_0402_1005Metric_CL05_H290'
def adjust(s):
 assert s.count('(size 0.56 0.62)')==2
 assert s.count('(at -0.48 0')==s.count('(at 0.48 0')==1
 return s.replace(old,new).replace('(size 0.56 0.62)','(size 0.46 0.60)').replace('(at -0.48 0','(at -0.455 0').replace('(at 0.48 0','(at 0.455 0')
shutil.copytree(src,dest,dirs_exist_ok=True)
library=dest/'Cyclope.pretty'
(library/(new+'.kicad_mod')).write_text(adjust((library/(old+'.kicad_mod')).read_text()))
p=dest/'Cyclope.kicad_pcb'
s=p.read_text()
a=s.rindex('\n\t(footprint ',0,s.index('(property "Reference" "C110"'))
z=s.index('\n\t)\n',a)
assert old in s[a:z]
s=s[:a]+adjust(s[a:z])+s[z:]
p.write_text(s.replace('CYCLOPE H288','CYCLOPE H290'))
p=dest/'F08.kicad_sch';s=p.read_text()
a=s.rindex('(property "Reference" "C110"');z=s.index('(property "LCSC"',a)
assert s[a:z].count(old)==1
p.write_text(s[:a]+s[a:z].replace(old,new)+s[z:])
b=k.LoadBoard(str(dest/'Cyclope.kicad_pcb'))
f=b.FindFootprintByReference('C110')
pads=list(f.Pads())
assert len(pads)==2 and all(xy(t.GetSize())==(.46,.60) for t in pads)
assert abs(abs(pads[0].GetPosition().y-pads[1].GetPosition().y)-910000)==0
b.BuildConnectivity();save(b)
