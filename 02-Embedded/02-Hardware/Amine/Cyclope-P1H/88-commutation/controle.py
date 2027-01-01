"""Contrôles du brochage, des fenêtres numériques et de la commande commune."""
import csv,math
from pathlib import Path
def read(n):
 with open(n+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
for b in ('bus','iso','od'):
 s=Path(b+'H88.log').read_text().lower()
 assert 'total elapsed time:' in s and not any(x in s for x in ('warning:', 'failed', 'error:'))
label='1OE 1B1 1B2 GND 1B3 1B4 VCC 2B1 2B2 GND 2B3 2B4 3B1 3B2 GND 3B3 3B4 VCC 4B1 4B2 GND 4B3 4B4 4OE 3OE 4A4 4A3 GND 4A2 4A1 VCC 3A4 3A3 GND 3A2 3A1 2A4 2A3 GND 2A2 2A1 VCC 1A4 1A3 GND 1A2 1A1 2OE'
p=read('broches')
assert [x['TI'] for x in p]==label.split()
for tag in ('CAM_','ESP_'):
 assert {x['net'][4:] for x in p if x['net'].startswith(tag)}=={x['net'] for x in read('../85-ov3660/pistes')}-{'MCLK'}
v=read('video')
assert len(v)==264 and len(read('bilan'))==12
for row in read('bilan'):
 group=[x for x in v if all(x[k]==row[k] for k in ('cas','type','VDD'))]
 assert len(group)==len(set((x['voie'],x['front']) for x in group))==22
 assert sum(int(x['stable']) for x in group)==int(row['valides'])
assert len(read('commandes'))==5
for x in read('commandes')[:3]:
 # Lumped rise time to 90%, low-side switch resistance omitted in this cross-check.
 assert abs(float(x['t10_90_ns'])-1.515*(float(x['pF'])+13)*math.log(9))<2
assert len(read('retours'))==5
for x in read('retours'):
 t=16000*float(x['ohm'])*math.log(3.3/3.05)+float(x['latence_us'])*1000
 t+=300*math.log((2.884-2.884*30/10030)/.884)+8+.5
 assert abs(float(x['iso_ns'])-t)<1
 assert (float(x['reserve_ns'])<0)==(float(x['pic_avant_mA'])>0)
assert len(read('drc'))==2 and all(int(x['Cuivres'])==4 and not int(x['Violations']) for x in read('drc'))
assert [int(x['Nombre']) for x in read('kicad')]==[10,0,0,0]
assert [x['etat'] for x in read('catalogue')]==['InStock','OutOfStock','InStock','InStock']
assert all(x['attendu']==x['lu'] for x in read('catalogue'))
print('48 broches, 264 fronts, 5 commandes, 5 coupures, 2 règles de cuivre. Témoin avec 10 erreurs ERC.')
