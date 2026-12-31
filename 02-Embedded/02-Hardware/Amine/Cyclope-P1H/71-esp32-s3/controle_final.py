"""Contrôles croisés après régénération des résultats."""
import csv,math
from pathlib import Path
def data(p):
 with open(p+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
for p,n in [('alimentation',72),('radio',27),('temperatures',60),('contact',27),('Integration',36),('broches',33),('enveloppe',16),('gardes',80),('assemblage',3),('images',4),('catalogue',14)]:
 assert len(data(p))==n,p
assert Path('Cyclope-P1.csv').read_bytes()==Path('Integration.csv').read_bytes()
assert sum(x['rail_ok']=='True' for x in data('alimentation'))==72
assert sum(x['mem_270']=='True' for x in data('alimentation'))==57
assert sum(x['Sous_moins_10_dB']=='True' for x in data('radio'))==14
for row in data('enveloppe'):
 assert abs(float(row['Solde_mm2'])-(float(row['Surface_libre_mm2'])-489.319-520.844-float(row['Réserve_U4_mm2'])-float(row['Noms_ajoutés_mm2'])))<.002
assert sum(x['mem_300']=='True' for x in data('alimentation'))==24
assert {(x['Cas'],x['Type'],int(x['Nombre'])) for x in data('drc')}=={('Bord','copper_edge_clearance',2),('Recul','Non_connectés',197),('Bord','Non_connectés',197)}
assert len(data('drc'))==3
assert all(x['Type']=='Non_connectés' for x in data('drc') if x['Cas']=='Recul')
assert any(x['Type']=='copper_edge_clearance' and x['Nombre']=='2' for x in data('drc') if x['Cas']=='Bord')
assert all(int(x['Marge_image'])>0 and x['SHA256_table'] in Path('tables.txt').read_text() for x in data('assemblage'))
assert all(int(x['Image_octets'])==1269472 for x in data('images'))
print('159 cas LTspice, 72 lignes CAO, 33 GPIO et 3 assemblages contrôlés')
