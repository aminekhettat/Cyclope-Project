import csv,sys,xml.etree.ElementTree as ET
from pathlib import Path
pins={}
for n in ('Principal','Protege'):
 root=ET.parse(Path(sys.argv[1])/(n+'.xml'))
 pins[n]={p.get('ref')+'.'+p.get('pin'):(r.get('name').split('/')[-1],p.get('pinfunction')) for r in root.findall('.//net') for p in r.findall('node')}
p=pins['Principal']
v=pins['Protege']
for x in csv.DictReader(open('../74-vigilance/interfaces.csv'),delimiter=';'):
 if x['variante']!='Marge':continue
 k='U4.'+x['U4']
 print(k,p[k],p[x['cote_ESP']],p[x['cote_camera']],p['J2.'+x['J2']])
for key in ('J6.1','U8.4','U9.1','R26.1','J1.1','U4.5','U4.6'):print(key,v.get(key))
rows=[x for x in csv.DictReader(open('../74-vigilance/interfaces.csv'),delimiter=';') if x['variante']=='Marge']
assert len(rows)==len(set(x['GPIO'] for x in rows))==16
for r in rows:
 net,io=p['U4.'+r['U4']]
 assert io=='IO'+r['GPIO'] and net==r['reseau_MCU']
 a=p[r['cote_ESP']][0]
 if a!=net:
  assert any({p[f'R{i}.1'][0],p[f'R{i}.2'][0]}=={net,a} for i in range(315,318))
 assert p[r['cote_camera']][0]==r['reseau_module']==p['J2.'+r['J2']][0]
assert p['U4.31']==('LED_CMD','IO38') and p['R404.1'][0]=='LED_CMD'
assert p['R404.2'][0]==p['TP46.1'][0]==v['J6.1'][0]==v['U9.1'][0]=='WDI'
assert v['U8.4'][0]=='ALIVE' and v['U4.5'][0]==v['U4.6'][0]==p['J4.1'][0]=='SYS'
assert p['J3.1'][0]=='BAT' and p['J3.3'][0]=='GND'
