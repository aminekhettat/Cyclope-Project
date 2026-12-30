"""Contrats d’intégration indépendants du générateur et bilan des deux modèles."""
from pathlib import Path
import sys,subprocess,csv,pcbnew,xml.etree.ElementTree as ET
sys.path.insert(0,'../05-verrou')
from resultats import lire
def save(n,rows):
 with open(n+'.csv','w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
xml=ET.fromstring(subprocess.check_output(['kicad-cli','sch','export','netlist','--format','kicadxml','-o','/dev/stdout','KiCad/Principal.kicad_sch']))
nets={(p.get('ref'),p.get('pin')):n.get('name').split('/')[-1] for n in xml.findall('.//net') for p in n.findall('node') if 'unconnected-' not in n.get('name')}
contracts={'U401':'GND GND IO_RESET_N CMD0 CMD1 CMD2 OE_N GND SCCB_EN USB500 STOP CHG_N INT_N BAT_SCL BAT_SDA V33',
'J3':'BAT TS GND','J4':'SYS GND MR_N PB RUN_EN ARM','J5':'PB GND BTN2 GND BTN3 GND',
'J2':'NC GND CSDA AVDD CSCL CRST CVS CPWDN CHS NC VIO Y9 CMCLK Y8 GND Y7 CPCLK Y6 Y2 Y5 Y3 Y4 NC NC',
'U101':'TS BAT BAT CE_N GND USB500 PG_N GND CHG_N SYS SYS BQ_ILIM VBUS TMR NC ISET GND',
'U201':'V33 GND CAM_REQ FAULT_N CAM_ILIM PRE','U2':'UV OV NC NC USB5 VBUS DVDT GND USB_ILIM NC',
'Q401':'STOP GND MR_N','R401':'IO_RESET_N GND','R402':'STOP GND','R41':'RUN_EN GND','C41':'RUN_EN GND',
'U4':'GND V33 ESP_EN D0 D1 D2 D3 D4 D5 D6 D7 PCLK DM DP IO3_PD IO46_PD HREF VSYNC MCLK_ESP RESET_ESP PWDN SIO_D SIO_C BAT_SDA BAT_SCL IO45_PD BOOT NC NC NC LED_CMD IO_RESET_N NC PG_N FAULT_N UART_RX UART_TX BTN3 BTN2 GND GND'}
def check(net):
 for r,s in contracts.items():
  for i,sig in enumerate(s.split(),1):assert net.get((r,str(i)),'NC')==sig,(r,i,sig)
check(nets)
for key,bad in [(('U401','11'),'CMD1'),(('J2','10'),'V33'),(('J3','2'),'GND'),(('U201','5'),'BQ_ILIM'),(('U4','33'),'DCDC_PG')]:
 try:check(nets|{key:bad})
 except AssertionError:continue
 raise AssertionError(key)
rows=[];inv={}
for r in csv.DictReader(open('nomenclature.csv',encoding='utf-8-sig'),delimiter=';'):
 ref=r['Repère'];a,b=r['Empreinte'].split(':');d=Path('KiCad' if a in ('P1A','Cyclope','Boutons') else '/usr/share/kicad/footprints')/(a+'.pretty')
 f=pcbnew.FootprintLoad(str(d),b);assert f,ref
 pads={x.GetNumber() for x in f.Pads() if x.GetNumber()}
 pins=dict(x.split('=') for x in r['Brochage'].split())
 assert pads==set(pins),ref
 for k,v in pins.items():assert nets.get((ref,k),'NC')==v,(ref,k)
 rows.append(dict(repère=ref,identifiants_distincts=len(pads),contrat_indépendant=len(contracts.get(ref,'').split())))
 if r['LCSC']:
  inv.setdefault((r['LCSC'],r['MPN']),[]).append('P-'+ref)
for r in csv.DictReader(open('../25-interfaces/achats.csv',encoding='utf-8-sig'),delimiter=';'):
 for x in r['lot_repere'].split():
  if x.startswith(('14V-','14T-')):inv.setdefault((r['code'],r['MPN']),[]).append(x)
assert len({k[0] for k in inv})==len(inv)
save('achats',[dict(code=k,MPN=m,quantite=len(v),lot_repere=' '.join(v)) for (k,m),v in sorted(inv.items())])
save('empreintes',rows)
print(len(rows),len(nets),sum(x['contrat_indépendant'] for x in rows),len(inv),sum(map(len,inv.values())))
a=lire('bus26',90);b=lire('repli26',54)
for x in a:
 x['reset_bas']=max(x['off0'],x['off1'])<.2*float(x['rail'])
 x['reset_haut']=x['run']>.8*float(x['rail'])
 x['montee_300ns']=x['rise']<=300e-9
 assert x['reset_bas']==(float(x['wet'])>1e4) and x['reset_haut']
 assert x['montee_300ns']==(float(x['capa'])<=150e-12)
for x in b:
 x['demarrage_inhibe']=max(x['pre'],x['preusb'])<.4
 x['repli']=max(x['fin'],x['finusb'])<.4 and x['finoe']>.8*float(x['rail'])
 assert x['repli']==(float(x['fuite'])>1e4 and x['cause']!='1')
 assert x['demarrage_inhibe']==(float(x['fuite'])>1e4 and x['cause']!='2')
save('bus',a);save('repli',b)
for c in sorted({x['capa'] for x in a}):print(c,max(x['rise'] for x in a if x['capa']==c))
