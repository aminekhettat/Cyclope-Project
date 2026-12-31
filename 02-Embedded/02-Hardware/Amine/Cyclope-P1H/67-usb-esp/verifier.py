from lire_usb import configurations
import csv
def rows(name):
 with open(name+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def unit():
 # Descripteurs synthétiques USB 2.0 à 100 et 500 mA
 dev=bytes([18,1]+[0]*15+[1])
 cfg=bytes([9,2,9,0,1,1,0,192,250])
 assert configurations(dev+cfg)==[dict(numero=1,autoalim=True,mA=500)]
 assert configurations(dev+cfg[:7]+bytes([128,50]))==[dict(numero=1,autoalim=False,mA=100)]
 for invalid in (b'',dev,dev+cfg[:-1],dev+cfg+cfg,dev+cfg[:2]+bytes(7)):
  try:configurations(invalid)
  except ValueError:continue
  raise AssertionError('Descripteur invalide accepté')
 print('7 contrôles synthétiques du lecteur USB')
unit()
for name,count in [('seuil',32),('ajuste',32),('retrait',72),('decharge',72),('partage',16),('partageRC',36)]:
 assert len(rows(name))==count
assert all(x['fenetre']=='True' for x in rows('partage'))
for c,ok in [('1e-06','True'),('2e-06','True'),('1.2e-05','False')]:
 a=[x for x in rows('partageRC') if x['downstream']==c]
 assert len(a)==12 and all(x['deux']==ok for x in a)
refs={x['Repère'] for x in rows('nomenclature')}
assert len(refs)==8 and refs=={x['Repère'] for x in rows('serigraphie')}
print('260 cas LTspice et 8 repères concordants')
