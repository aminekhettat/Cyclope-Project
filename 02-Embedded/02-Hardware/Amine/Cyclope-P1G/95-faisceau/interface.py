"""Contrôle du câblage complet des cinq cartes, depuis les exports KiCad."""
import csv,xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter
import hashlib
def rows(p):
 return list(csv.DictReader(open(p,encoding='utf-8-sig'),delimiter=';'))
def write(p,h,records):
 with open(p,'w',encoding='utf-8-sig') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h);w.writerows(records)
targets=['P90','P93','V90','V93','T21','S67']
N={};M={};files=set()
for key in targets:
 a=ET.parse('essais/'+key+'.xml')
 n={};m={}
 for net in a.findall('.//net'):
  for x in net.findall('node'):
   pin=x.get('ref')+'.'+x.get('pin')
   assert pin not in n,(key,pin)
   n[pin]=net.get('name').split('/')[-1]
 for x in a.findall('.//comp'):
  m[x.get('ref')]=tuple(x.findtext(k) or '' for k in ('fields/field[@name="LCSC"]','fields/field[@name="MPN"]','value','footprint'))
 N[key]=n;M[key]=m
 pro=Path(a.findtext('design/source'))
 assert pro.is_file() and not pro.is_absolute()
 for p in pro.parent.rglob('*'):
  if p.suffix in ('.kicad_pcb','.kicad_sch','.kicad_pro','.kicad_mod','.kicad_sym') and p.is_file():files.add(p)
 print(key,len(m),'repères',len(n),'broches')
assert N['V90']==N['V93'] and M['V90']==M['V93']
assert {i:n for i,n in N['P90'].items() if i.startswith('U4.')}=={i:n for i,n in N['P93'].items() if i.startswith('U4.')}
assert M['P90']['U4']==M['P93']['U4'] and M['P90']['U4'][1]=='ESP32-S3-WROOM-1-N16R8'
def verify(k,r,seq):
 for i,nom in enumerate(seq.split(),1):
  pin=r+'.'+str(i)
  assert N[k][pin]==nom,(k,pin,N[k][pin],nom)
for k in ('V90','V93'):
 for r,seq in dict(R7='RUN EMIT',D5='EN EMIT',R28='RUN BLOC',Q1='BLOC GND SHUNT',R27='INH SHUNT',R29='BLOC GND',U8='SAFE GND NRUN ALIVE AON',U9='WDI GND SAFE VALID AON ALIVE',R1='AON PB',R25='SYS MR_N',C4='EN GND').items():verify(k,r,seq)
 assert N[k]['U2.1']=='SAFE' and N[k]['U2.9']=='RUN'
for k in ('P90','P93'):
 for r,seq in dict(R404='LED_CMD WDI',Q2='INH GND DRAIN',R43='RUN_EN DRAIN',R42='SYS INH',C42='SYS INH',C41='RUN_EN GND',R41='RUN_EN GND').items():verify(k,r,seq)
 assert N[k]['U4.31']=='LED_CMD'
for i,n in enumerate(['PB','BTN2','BTN3'],1):
 verify('T21','R'+str(i),n+' KEY'+str(i))
 verify('T21','D'+str(i),'KEY'+str(i)+' GND')
 verify('T21','SW'+str(i),'KEY'+str(i)+' GND')
verify('S67','RT1','TEMP GND')
assert M['S67']['RT1'][:2]==('C13564','NCP18XH103F03RB')
pins=[]
def path(a,p,n,b,q,l):
 for rev in ('90','93'):
  idx={'P':'P'+rev,'V':'V'+rev,'T':'T21','A':'S67','B':'S67'}
  assert N[idx[a]][p]==n and N[idx[b]][q]==l,(rev,a,p,b,q)
 pins.append((a,p,n,b,q,l))
for i,n in enumerate('SYS GND MR_N PB RUN_EN INH'.split(),1):path('P','J4.'+str(i),n,'V','J1.'+str(i),'EN' if i==5 else n)
for i,n in enumerate('PB GND BTN2 GND BTN3 GND'.split(),1):path('P','J5.'+str(i),n,'T','J1.'+str(i),n)
path('P','TP46.1','WDI','V','J6.1','WDI')
for j,s in enumerate('AB'):
 path('V',f'J{2+j*2}.1','TEMP'+s,s,'J1.1','TEMP')
 path('V',f'J{3+j*2}.1','GND',s,'J2.1','GND')
assert len(pins)==17 and len({(x[i],x[i+1]) for x in pins for i in [0,3]})==34
write('cablage.csv',['Carte','Broche','Signal','Vers','Broche cible','Signal cible'],pins)
for rev,folder in [('90','../90-fronts'),('93','../93-protection')]:
 noms={'P':'P'+rev,'90V':'V'+rev,'21T':'T21','67A':'S67','67B':'S67'}
 actual={a+'-'+r:v[:2] for a,k in noms.items() for r,v in M[k].items() if v[0]}
 doc={}
 for row in rows(folder+'/ensemble.csv'):
  rr=row['lot_repere'].split()
  assert len(rr)==int(row['quantite'])
  for r in rr:
   assert r not in doc
   doc[r]=row['code'],row['MPN']
 assert actual==doc,sorted(set(actual.items())^set(doc.items()))[:6]
 assert [tuple(x.values())[:4] for x in rows(folder+'/liaisons.csv')]==[(p,n,q,l) for a,p,n,b,q,l in pins[:6]]
 print(rev,len(actual),'positions à acheter',len(set(actual.values())),'références distinctes',len(pins),'fils')
 files.update(Path(folder)/p for p in ['ensemble.csv','liaisons.csv','Cyclope-'+('Fronts' if rev=='90' else 'Protection')+'.blend'])
write('sources.csv',['Chemin','SHA256'],[(str(p),hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(files)])
for k in ('P90','P93'):
 for p in ['J4.1','U101.10','U101.11','C102.1','C5.1','C6.1','C7.1']:
  assert N[k][p]=='SYS'
 for p in ['J4.2','C102.2','C5.2','C6.2','C7.2']:
  assert N[k][p]=='GND'
 print(k,'SYS',[(p,M[k][p][2]) for p in ['C102','C5','C6','C7']])
for k in ('V90','V93'):
 assert all(N[k][p]=='SYS' for p in ('C11.1','C12.1','J1.1'))
 assert all(N[k][p]=='GND' for p in ('C11.2','C12.2','J1.2'))
 print(k,'SYS',[(p,M[k][p][2]) for p in ['C11','C12']])
