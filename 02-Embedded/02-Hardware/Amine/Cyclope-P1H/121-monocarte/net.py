"""Consolider les réseaux sur la copie H121. Les numéros de J2 sont physiques."""
import csv,sys,re,uuid,shutil,os
from pathlib import Path
out=Path('KiCad');out.mkdir(exist_ok=True)
E=Path('../../Cyclope-P1E/Dossier')
def rows(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.reader(f,delimiter=';'))
def save(p,lines):
 with open(p,'w') as f:csv.writer(f,delimiter=';',lineterminator='\n').writerows(lines)
def uid(s):return str(uuid.uuid5(uuid.NAMESPACE_URL,'cyclope/gen3/h121/'+s))
def key(r):return re.sub(r'\d+','',r),int(re.search(r'\d+',r)[0])
parts={};pins={};page={}
for r,i,n,t,v in rows('temoin.csv'):
 if not i:continue
 if not v or v.startswith('unconnected-'):v='NC'
 pins.setdefault(r,{})[i]=[n,t or 'passive',v]
for r,val,fp,mp,c,*_ in rows(E/'Catalogue.csv')[1:]:
 if r in pins:parts[r]=[val,mp,c,fp]
for r in pins:
 if r.startswith('TP'):parts[r]=[pins[r]['1'][2],'','','TestPoint:TestPoint_Pad_D1.0mm']
parts['J3']=['ACH 3','BM03B-ACHSS-GAN-ETF(LF)(SN)','C5118705','P1A:ACH3_H35']
assert set(pins)==set(parts),(pins.keys()-parts.keys())
def net(r,i,v):pins[r][str(i)][2]=v
def add(r,val,mp,c,fp,v,names='',types=''):
 parts[r]=[val,mp,c,fp];pins[r]={}
 for j,a in enumerate(v.split()):
  pins[r][str(j+1)]=[names.split()[j] if names else str(j+1),dict(i='input',o='output',p='power_out',v='power_in',d='open_collector',t='tri_state',x='passive')[types[j] if types else 'x'],a]
def use(path,only=None):
 for r,val,mp,c,fp,v in rows('../'+path+'/nomenclature.csv')[1:]:
  if only is not None and r not in only.split():continue
  if r.startswith('TP'):val=v
  add(r,val,mp,c,fp,v)
def copy(r,s,v):add(r,*parts[s],v)
def tp(i,v):add('TP'+str(i),v,'','','TestPoint:TestPoint_Pad_D1.0mm',v,'TP')
for r in 'C14 C16 C29 R29 R30 R31'.split():del parts[r],pins[r]
for pp in pins.values():
 for p in pp.values():p[2]=dict(V15='DVDD',V28='AVDD',VIO='DOVDD',PG='PG_MR').get(p[2],p[2])
use('48-veille/protegee')
use('56-double-surveillance','R89 R85 R56 U56 C56 U81 C12 R14 TP24')
use('54-configurations','R21 R34 R33 TP1')
use('95-video','U95 U96 C91 C92 C93 C94 C95 C96 R32 R95')
use('113-temporisation/RC')
use('109-reset-local')
use('30-arret','U301 C301')
for i,v in enumerate('REQ_IO ESP_EN EN_IO REQ_A ESP_EN EN_A GND EN_CORE REQ_D ESP_EN NC GND GND V33 GND'.split(),1):net('U301',i,v)
for i,n in enumerate(('REQ_IO','REQ_A','REQ_D'),151):copy('R'+str(i),'R6' if i==153 else 'R15',n+' GND')
net('U153',3,'EN_CORE')
for i,v in {1:'CHGLED',16:'NC',18:'AL1',19:'AL2',29:'PWROK'}.items():net('U1',i,v)
net('U3',1,'V33_EN');net('R6',2,'V33')
net('D9',1,'CHGLED');net('R23',1,'VRTC');net('TP21',1,'CHGLED')
for i,v in {15:'ADC_A',21:'GPIO13',20:'GPIO12',31:'ARM38',32:'REQ_IO',33:'REQ_A',34:'REQ_D',35:'BTN3',36:'GPIO44',38:'ADC_IO',39:'IRQ'}.items():net('U4',i,v)
copy('R35','R15','AL1 ADC_IO');copy('R36','R15','AL2 ADC_A');copy('R37','R15','ADC_IO GND');net('R26',1,'ADC_A')
copy('R163','R6','ARM38 GND')
for r,a in [('R24','SIO_C'),('R25','SIO_D'),('R38','RESETB'),('R39','PWDN')]:copy(r,'R23',a+' DOVDD')
copy('U97','U95','DOVDD A_HREF A_VSYNC A_PCLK GND GND NC PCLK VSYNC HREF V33 RESETB')
for r in ['U95','U96']:net(r,12,'RESETB')
add('U161','74LVC1G08','74LVC1G08GW,125','C12512','Package_TO_SOT_SMD:SOT-353_SC-70-5','MCLK_ESP RUN GND DRV DOVDD','A B GND Y VCC','iivov')
copy('C161','C91','DOVDD GND')
for r,v in [('Q1','KILL_LOCAL GND RESETB'),('Q2','GATE_PWDN GPIO13 PWDN')]:
 add(r,'BSS806N','BSS806NH6327','C151480','Package_TO_SOT_SMD:SOT-23',v,'G S D')
copy('R40','R34','RUN GATE_PWDN')
# H117 : numéros de la languette et de la pastille, jamais un miroir graphique.
j=pins['J2'];pins['J2']={str(25-int(i)) if i.isdigit() else i:a for i,a in j.items()}
for i,a in pins['J2'].items():
 v=a[2]
 if v in ('D0','D1','D2','D3','D4','D5','D6','D7','HREF','PCLK','VSYNC'):a[2]='A_'+v
 if v=='RESET':a[2]='RESETB'
for i,v in [(22,'AL1'),(23,'AL2'),(25,'RUN'),(26,'RESETB'),(27,'MCLK'),(28,'PWROK'),(29,'EN_CORE'),(30,'Q2')]:tp(i,v)
for r in parts:
 if r.startswith('TP'):parts[r][0]=pins[r]['1'][2]
for r,ns,ts in [
('U151','VIN GND ON CT QOD OUT','vvixxp'),('U152','VIN GND ON CT QOD OUT','vvixxp'),
('U153','IN GND EN NC OUT','vvixp'),('U56','VDD SENSE CT MR GND RESET EP','vixivdv'),
('U81','GND RESET MR VCC','voiv'),('U301','1A 1B 1Y 2A 2B 2Y GND 3Y 3A 3B 4Y 4A 4B VCC EP','iioiiovoiioiivv'),
('U601','CLR1 D1 CLK1 PRE1 Q1 nQ1 GND nQ2 Q2 PRE2 CLK2 D2 CLR2 VCC EP','iiiioov ooiiiivv'.replace(' ','')),
('U109','A B GND Y VCC','iivov'),('U110','B GND A Y VCC C','iviovi'),('U111','B GND A Y VCC C','iviovi'),
*[(r,'VCCA A1 A2 A3 A4 GND B4 B3 B2 B1 VCCB OE','viiiivttttvi') for r in ['U95','U96','U97']]]:
 assert len(ns.split())==len(ts)==len(pins[r]),r
 for a,n,t in zip(pins[r].values(),ns.split(),ts):a[:2]=[n,dict(i='input',o='output',p='power_out',v='power_in',d='open_collector',t='tri_state',x='passive')[t]]
titles=['USB-C et protection','Charge et jauge AXP2101','Buck-boost 3,3 V','Surveillance et reset','ESP32-S3 WROOM','Touches et retour de charge','Rails caméra','Séquence et autorisation','Horloge et commandes','Vidéo DVP et nappe']
def group(num,s):
 for r in s.split():
  assert r in parts and r not in page,r
  page[r]=num
group(1,'J1 U2 R1 R2 R3 R4 R16 R17 R18 R19 R20 D1 D2 D3 D4 D5 C36 C37 TP10 TP11')
group(2,'U1 J3 C1 C25 C26 C27 C28 R5 R6 R12 R13 TP12 TP18 TP19 TP20 TP28')
group(3,'U3 L1 R9 R10 R11 TP13 TP5 TP6')
group(4,'U56 U81 R89 R85 R56 C56 C12 R14 TP24 TP4')
group(5,'U4 C21 C22 R15 R26 R27 R28 TP1 TP2 TP3 R33 R35 R36 R37')
group(6,'SW1 SW2 SW3 D6 D7 D8 D9 R21 R22 R23 R34 TP7 TP8 TP9 TP21')
group(7,'U151 U152 U153 D481 C151 C152 C153 C154 C155 C156 C481 C482 C17 C18 C19 TP14 TP15 TP16 TP17 TP22 TP23')
group(8,'U301 U601 U110 U111 R110 R112 R113 C110 C112 C113 C301 C601 R151 R152 R153 R163 TP25 TP29 TP30')
group(9,'U161 U109 C161 C109 R109 R24 R25 R32 R38 R39 R40 R95 Q1 Q2 TP26 TP27')
group(10,'J2 U95 U96 U97 C91 C92 C93 C94 C95 C96')
for r in parts:
 if r not in page:
  assert r.startswith('C'),r
  page[r]=3
save('BOM.csv',[['Page','Repere','Valeur','Fabricant_MPN','JLCPCB','Empreinte','Pose']]+[[page[r],r,*parts[r],'DNP' if r=='R33' else 'PCB' if r.startswith('TP') else 'CMS'] for r in sorted(parts,key=key)])
save('connexions.csv',[['Ref','Pad','Fonction','Type','Net']]+[[r,i,*a] for r in sorted(parts,key=key) for i,a in pins[r].items()])
