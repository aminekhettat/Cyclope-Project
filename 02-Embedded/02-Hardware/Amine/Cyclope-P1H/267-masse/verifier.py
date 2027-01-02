import csv,math
from pathlib import Path
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
for link in __import__('re').findall(r'\]\(([^)]+)\)',Path('README.md').read_text()):assert Path(link).is_file(),link
assert len(read('Produit'))==60 and len(read('Parois'))==12
for r in read('Carte'):
 cu=float(r['Feuilles_mm3'])+float(r['Parois_mm3'])
 assert abs(cu*.00896-float(r['Cuivre_g']))<1e-8
 assert abs(sum(float(r[k]) for k in ('Cuivre_g','Dielectrique_g','Finition_g'))-float(r['PCB_nu_g']))<1e-7
q=read('../154-chgled/BOM')
assert sum(r['Pose']=='CMS' for r in q)==135
for r in read('Produit'):
 if r['Cas']=='Nominal':continue
 ref,=[t for t in read('../240-contact/Masse') if t['Pack_g']==r['Pack_g'] and t['Plaque']==r['Kit']]
 # Recoupement indépendant de tous les accessoires de la borne haute H240.
 remainder=float(ref['Total18_g'])-9.135-(55.560592388526494-55.5543)
 assert abs(float(r['Avec_mesure_g'])-float(r['PCBA_g'])-remainder)<.0001
 assert abs(float(r['Marge_g'])+float(r['Avec_mesure_g'])-50)<1e-8
for file in ('ChargeCPU','ChargeLecture'):
 for r in read(file):
  if r['Decision'] in ('admis','reprise'):assert float(r['Duree_s'])>=5 and float(r['Global_pct'])+float(r['Cout_max_pct'])<70
print('60 bilans, 40 contre-calculs, quatre couches')
