"""Chemins de maintien sous tension sur la copie H182, hors charges et courants inverses."""
import csv,shutil,tempfile,itertools
from pathlib import Path
import pcbnew as k
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
def emit(p,header,rows):
 with open(p,'w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(header.split());w.writerows(rows)
with tempfile.TemporaryDirectory() as d:
 cp=Path(d)/'carte'
 shutil.copytree('../182-couloir/Couloir',cp)
 pcb=k.LoadBoard(str(cp/'Cyclope.kicad_pcb'))
 pins={(f.GetReference(),p.GetNumber()):p.GetNetname() for f in pcb.GetFootprints() for p in f.Pads()}
net={(r[0],r[1]):r[-1] for r in list(csv.reader(open('../154-chgled/connexions.csv'),delimiter=';'))[1:]}
traces=[]
def fil(n,*points):
 for pin in points:
  ref,p=pin.split('.')
  assert net[ref,p]==pins[ref,p]==n,(ref,p,n,net[ref,p],pins[ref,p])
  traces.append((n,pin))
fil('V33','U3.6','U4.2','U301.14','D481.2','U81.4','U56.1')
fil('VIN_D','D481.1','U153.1')
fil('ESP_EN','U4.3','U81.2','U301.2','U301.5','U301.10')
fil('PG_MR','U81.3','U3.5','U56.6')
fil('V33_EN','U3.1','R89.2','R85.1')
fil('PWROK','R89.1','U1.29')
fil('AL1','U1.18','U151.1','R35.1')
fil('AL2','U1.19','U152.1','R36.1')
fil('SDA','U4.24','U1.39')
fil('SCK','U4.25','U1.40')
fil('GND','R151.2','R152.2','R153.2')
fil('REQ_IO','U4.32','U301.1','R151.1')
fil('REQ_A','U4.33','U301.4','R152.1')
fil('REQ_D','U4.34','U301.9','R153.1')
fil('EN_IO','U301.3','U151.3')
fil('EN_A','U301.6','U152.3')
fil('EN_CORE','U301.8','U153.3','U109.2','U601.1')
fil('DOVDD','U151.6','U151.5','J2.14')
fil('AVDD','U152.6','U152.5','J2.21')
fil('DVDD','U153.5','J2.15')
emit('Chemins.csv','Reseau Broche',traces)
faults={int(z['Ordre']):int(z['Masque_final']) for z in read('../190-cycle/Cycles.csv') if int(z['Masque_final'])}
assert faults=={8:4,10:2,12:1}
rows=[]
for ordre,mask in sorted(faults.items()):
 rail={4:'DVDD',2:'AVDD',1:'DOVDD'}[mask]
 for defaut in ('ordre_perdu','REQ_force','EN_force','passage_permanent'):
  for retry,reset,aldo,bus in itertools.product((0,1),repeat=4):
   req=(defaut=='ordre_perdu' and not retry) or defaut=='REQ_force'
   en=(req and not reset) or defaut=='EN_force'
   passant=en or defaut=='passage_permanent'
   source=rail=='DVDD' or not(aldo and bus and not reset)
   rows.append([ordre,rail,defaut,retry,reset,aldo,bus,int(req),int(en),int(source),int(passant and source)])
emit('Cas.csv','Ordre Rail Defaut Reessai ESP_EN_bas ALDO_off_demande I2C_disponible REQ EN Source_presente Chemin_alimente',rows)
assert len(rows)==192
for r in rows:
 _,rail,d,retry,reset,aldo,bus,_,_,_,alim=r
 if not (retry or reset or aldo):assert alim
 if d=='ordre_perdu' and retry:assert not alim
 if d=='REQ_force' and reset:assert not alim
 if d in ('EN_force','passage_permanent'):
  assert bool(alim)==(rail=='DVDD' or not(aldo and bus and not reset))
print(len(traces),'broches',len(rows),'états')
