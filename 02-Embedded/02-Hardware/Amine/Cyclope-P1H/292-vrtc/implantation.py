"""Affectation de la géométrie Murata GRM155 sur C110 uniquement."""
from base import *
import re
old='C_0402_1005Metric_H244';new='C_0402_1005Metric_GRM155_H292'
def adjust(s):
 assert s.count('(size 0.56 0.62)')==2
 assert s.count('(at -0.48 0')==s.count('(at 0.48 0')==1
 return s.replace(old,new).replace('(size 0.56 0.62)','(size 0.44 0.56)').replace('(at -0.48 0','(at -0.46 0').replace('(at 0.48 0','(at 0.46 0')
shutil.copytree(src,dest,dirs_exist_ok=True)
library=dest/'Cyclope.pretty'
(library/(new+'.kicad_mod')).write_text(adjust((library/(old+'.kicad_mod')).read_text()))
p=dest/'Cyclope.kicad_pcb'
s=p.read_text()
a=s.rindex('\n\t(footprint ',0,s.index('(property "Reference" "C110"'))
z=s.index('\n\t)\n',a)
assert old in s[a:z]
s=s[:a]+adjust(s[a:z])+s[z:]
p.write_text(s.replace('CYCLOPE H291','CYCLOPE H292'))
p=dest/'F08.kicad_sch';s=p.read_text()
a=s.rindex('(property "Reference" "C110"');z=s.index('(pin "1"',a)
assert s[a:z].count(old)==1
p.write_text(s[:a]+s[a:z].replace(old,new).replace("C1525","C71629").replace("CL05B104KO5NNNC","GRM155R71C104KA88D")+s[z:])
b=k.LoadBoard(str(dest/'Cyclope.kicad_pcb'))
f=b.FindFootprintByReference('C110')
pads=list(f.Pads())
assert len(pads)==2 and all(xy(t.GetSize())==(.44,.56) for t in pads)
assert abs(abs(pads[0].GetPosition().y-pads[1].GetPosition().y)-920000)==0
b.BuildConnectivity();save(b)
assert 'C71629' in p.read_text() and 'GRM155R71C104KA88D' in p.read_text()
with open('../154-chgled/BOM.csv') as f:header,*rows=csv.reader(f,delimiter=';')
fps={t.GetReference():str(t.GetFPID().GetLibNickname())+":"+str(t.GetFPID().GetLibItemName()) for t in b.GetFootprints()}
assert len(rows)==len(fps)==166
for r in rows:
 r[5]=str(fps[r[1]])
 if r[1]=='C110':r[3:5]=['GRM155R71C104KA88D','C71629']
with open('BOM.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(header);w.writerows(rows)
