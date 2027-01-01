from pathlib import Path
import csv
def data(p):
 with open(p+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
for p,n in [('cuivre',6),('pochoir',2),('projection',2),('traces',12),('budget',42),('masses_lcsc',53),('priorites',50),('catalogue',50),('flexion',1200),('couplage',1500),('colonne',6),('kicad',4),('perçages',189)]:
 assert len(data(p))==n,p
assert all(abs(float(r['Écart_pct']))<.55 for r in data('traces') if r['Couche'].endswith('.Cu'))
for a,b in zip(data('pochoir'),data('cuivre')[4:]):
 assert abs(float(a['Union_mm2'])/float(b['Net_mm2'])-1)<.003
assert [int(r['Nombre']) for r in data('kicad')]==[10,0,0,0]
assert {r['Voisin'] for r in data('jeu') if float(r['Jeu_mm'])<0}=={'Ancien U2'}
assert Path('X55-appui.blend').stat().st_size>10000
assert all(float(r['Rapport'])<1 for r in data('colonne') if r['Cas']=='droite')
assert all(float(r['Rapport'])>1 for r in data('colonne') if r['Cas']=='renforcée')
rows=data('catalogue')
assert {r['code']:r['attendu'] for r in rows}=={r['code']:r['MPN'] for r in data('priorites')}
ok=[r for r in rows if r['verdict']=='catalogue']
print('JLCPCB',len(ok),sum(int(r['unite_comparee']) for r in ok),[r['code'] for r in rows if r not in ok])
if len(ok)==50:print('USD',*[round(sum(int(r['unite_comparee'])*float(r[k]) for r in rows),4) for k in ('min_USD','max_USD')])
print('KiCad, Gerber, flexion et jeux contrôlés')
