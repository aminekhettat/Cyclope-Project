"""Adapter les deux coupons à partir de la révision 98."""
from pathlib import Path
import re,sys
src=Path('../98-filtrage')
for group in ('Serie','Double'):
 dest=Path(group);dest.mkdir(exist_ok=True)
 bis=group=='Double'
 def get(name):return (src/name).read_text()
 schema=get('schema.py').replace('f98/','f99'+group+'/').replace('P1G-98','P1G-99 '+group)
 mlcc=('10u','C15850','CL21A106KAYNNNE') if bis else ('22u','C45783','CL21A226MAQNNNE')
 new=''
 for i,net in enumerate(['PLUS MIL_A','MIL_A MOINS','PLUS MIL_B','MIL_B MOINS'][:4 if bis else 2]):
  new+=f"component('C{i+4}','{mlcc[0]}','Capacitor_SMD:C_0805_2012Metric','{mlcc[1]}','{mlcc[2]}',{45.72+i*60.96:.2f},172.72,'{net}')\n"
 schema=re.sub("^component\\('C4'.*\n",new,schema,flags=re.M).replace('20,182','20,187')
 (dest/'schema.py').write_text(schema)
 board=get('cuivre.py').replace('P1G 98','P1G 99'+group[0])
 board=board.replace('R7=(12.68,7.9),R8=(12.68,9.7),C4=(14.6,8.52)','R7=(12.4,6.15),R8=(12.4,11.3),C4=(14.45,6.8),C5=(14.45,10.25)')
 board=board.replace('"C4":-90','"C4":-90,"C5":-90,"C6":-90,"C7":-90')
 routes=get('routes.py').split("track('MES',.17")[0]
 routes+="""
track('MES',.17,(10.6,8.0375),(11.05,7.5875),(11.05,6.99),(11.89,6.15))
track('SYS_V',.17,(10.6,10.9625),(11.5525,10.9625),(11.89,11.3))
track('PLUS',.17,(12.91,6.15),(13.21,5.85),(14.45,5.85),(15.32,5.85),(17.65,8.18),(17.65,8.75),(17.8,8.75))
track('MOINS',.17,(12.91,11.3),(13.01,11.2),(14.45,11.2),(15.44,10.21),(15.44,9.17),(16.48,9.17),(16.56,9.25),(17.8,9.25))
"""
 if bis:
  def shift(m):return '('+str(round(float(m[1])+2.4,5))+',' if float(m[1])>=14.4 else m[0]
  routes=re.sub(r'\(([0-9.]+),',shift,routes)
  routes=routes.replace('(13.21,5.85),','(13.21,5.85),(14.45,5.85),').replace('(13.01,11.2),','(13.01,11.2),(14.45,11.2),')
  board=board.replace('W,H=30,22','W,H=32.4,22').replace('root=ET',"""for r in list(xy):
 if xy[r][0]>=14.4:xy[r]=(xy[r][0]+2.4,xy[r][1])
xy.update(C6=(14.45,6.8),C7=(14.45,10.25))
root=ET""")
  board=''.join(re.sub(r'\(([0-9.]+),',shift,l) if 'P1G 99' in l else l for l in board.splitlines(True))
 routes+="track('MIL_A',.2,("+('16.85' if bis else '14.45')+",7.75),("+('16.85' if bis else '14.45')+",9.3))\n"
 if bis:routes+="track('MIL_B',.2,(14.45,7.75),(14.45,9.3))\n"
 (dest/'cuivre.py').write_text(board)
 (dest/'routes.py').write_text(routes)
