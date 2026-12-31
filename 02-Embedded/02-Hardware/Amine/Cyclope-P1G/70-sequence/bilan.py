import sys,csv,xml.etree.ElementTree as ET
sys.path.insert(0,'../05-verrou')
from resultats import lire
root=ET.parse(sys.argv[1])
nets={(n.get('ref'),n.get('pin')):r.get('name').split('/')[-1] for r in root.findall('.//net') for n in r.findall('node')}
for j,net in enumerate('GND GND IO_RESET_N CMD0 CMD1 CMD2 OE_N GND SCCB_EN USB500 STOP CHG_N INT_N BAT_SCL BAT_SDA V33'.split(),1):
 assert nets['U401',str(j)]==net
for pin,net in [(32,'IO_RESET_N'),(35,'FAULT_N'),(24,'BAT_SDA'),(25,'BAT_SCL')]:
 assert nets['U4',str(pin)]==net
for ref,val,net in [('R102','680','USB500'),('R402','680','STOP'),('R302','10k','SCCB_EN'),('R201','4k7','CAM_REQ'),('R208','1k','CMD0')]:
 assert root.find('.//comp[@ref="'+ref+'"]/value').text==val
 assert nets[ref,'1']==net and nets[ref,'2']==('CAM_REQ' if ref=='R208' else 'GND')
a=lire('reset70',81)
with open('mesures.csv','w') as f:
 w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
for m in ('128','224','247'):
 for wet in ('1000000','10000','1000'):
  g=[r for r in a if r['mask']==m and r['wet']==wet]
  assert len(g)==9
  print(hex(int(m)),wet,*[round(max(r[k] for r in g),4) for k in ['usbpic','stoppic','reqpic','sccbpic','reqfin']])
