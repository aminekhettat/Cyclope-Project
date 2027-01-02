"""Reprendre les contrôles H238 en imposant les changements autorisés."""
import sys
from pathlib import Path
sys.path.insert(0,'../238-druid')
s=Path('../238-druid/audit.py').read_text()
s=s.replace("['H227','A','B','C']","['H227','V1','V2']").replace("Path('test-reports',n,","Path('../238-druid/test-reports' if n=='H227' else 'test-reports',n,")
s=s.replace("if p.is_file()", "if name=='V2' and p.name in ['F03.kicad_sch','F05.kicad_sch','F07.kicad_sch']:continue\n  if p.is_file()")
s=s.replace("({'TP8'} if name=='C' else set())","dict(H227=set(),V1={'C7','C18'},V2={'C7','C8','C17','C18','C19','C22'})[name]")
s=s.replace("({'BTN2'} if name=='C' else set() if name=='H227' else {'ARM_N','ESP_EN'})","(set() if name=='H227' else {'VSYS','GND','DVDD'})")
s=s.replace("assert signatures(name)==signatures('H227')","print('Nouvelles signatures',len(list((signatures(name)-signatures('H227')).elements())))")
s=s.replace("if name=='C':assert not altered","if name=='V1': v1=channels,tracks,vias,pads\n if name=='V2':assert (channels,tracks,vias,pads)==v1")
exec(compile(s,'audit.py','exec'))
