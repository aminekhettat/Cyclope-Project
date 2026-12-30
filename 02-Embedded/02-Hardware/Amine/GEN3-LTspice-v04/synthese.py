import csv,math
from pathlib import Path
p=Path('rapports')
def rows(name):return list(csv.DictReader((p/(name+'.csv')).open(),delimiter=';'))
def write(name,data):
 with (p/(name+'.csv')).open('w') as f:
  w=csv.DictWriter(f,data[0],delimiter=';');w.writeheader();w.writerows(data)
aut=[]
for r in rows('Prototype'):
 if r['niveau']!='3.7':continue
 for name,current in [('radio et camera 453 mA',float(r['ibat_tx'])),('palier 398 mA',float(r['ibase'])),('pointe maintenue fictive',float(r['cellule']))]:
  for utile in [.8,.9]:
   aut.append(dict(profil=name,Icell_A=current,fraction=utile,heures_1200mAh=1.2*utile/current,mAh_2h=math.ceil(2000*current/utile),mAh_4h=math.ceil(4000*current/utile)))
write('Autonomie',aut)
power=[]
for r in rows('Charge'):
 i=float(r['iusb']);bat=float(r['cellule'])
 power.append(dict(limite_A=r['plafond'],usb_A=i,cellule_A=bat,perte_lineaire_W=i*(5-3.7+bat*(.08+.075)),perte_fet_W=bat**2*.075))
write('Thermique',power)
filtered=[]
for r in rows('Matrice'):
 if r['nom']=='cuivre' and abs(float(r['co'])-33e-6)<1e-8:
  filtered.append({k:r[k] for k in 'id eoc awg m rl ligne chute_V watt entree source_min creux haut'.split()})
write('Cables',filtered)
checks=[]
for name,n in dict(Matrice=172,Bus=6,Bus18=6,Branchement=18,Rampe=27,Coupure=18,Traduction=9,Camera=3,CameraXC=3,Sequence=3,Ensemble=4,Prototype=4,Charge=4,Marges=9).items():
 data=rows(name)
 assert len(data)==n
 checks.append(dict(banc=name,cas=n))
for r in rows('Prototype'):
 assert 3<float(r['creux'])<float(r['haut'])<3.6
 assert .89<float(r['pic'])<.92
 assert abs(float(r['ligne'])**2*.11052-float(r['watt']))<.001
 assert float(r['tcore'])<.0065 and float(r['tana'])<.0065
for r in rows('Traduction'):assert float(r['montee_esp'])<1e-6
for r in rows('BOM'):
 if r['code']:assert int(r['stock_affiche'])>0 and r['reference']
write('Controle',checks)
print(sum(r['cas'] for r in checks),len(set(r['code'] for r in rows('BOM') if r['code'])))
