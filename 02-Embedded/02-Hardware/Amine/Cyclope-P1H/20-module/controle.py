"""Contrôles croisés sans Blender, à partir des exports."""
import csv,math
from pathlib import Path
def read(n):
    with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def volumes(n):
    with open(n+'.csv') as f:return {r[0]:list(map(float,r[1:])) for r in list(csv.reader(f,delimiter=';'))[1:]}
a=volumes('Integration')
assert a==volumes('Cyclope-P1')
ant=a['antenne_cuivre']
p=a['Diffuseur']
assert p[0]<=ant[0]<ant[1]<=p[1] and p[3]<ant[2] and p[5]<ant[4]
# En Z minimal, l'abscisse se projette sur la plaque. La cote Y est bornée.
print('Distance cuivre RF-plaque, borne basse et haute mm',*[round(math.hypot(ant[4]-p[5],y-p[3]),4) for y in ant[2:4]])
print('Début cuivre moins bord haut mm',round(ant[4]-a['Carte'][5],5))
pins=read('contacts')
assert sorted(int(r['pastille']) for r in pins)==list(range(1,41))
assert all(min(float(r[k]) for k in ['marge_X','marge_Z'])>=0 for r in pins)
assert len(read('bord'))==7
for i in read('bord'):
    assert all(int(i[k])==0 for k in 'autres_050 erreurs_étude non_connectés parité'.split())
    assert int(i['erreurs_050'])==(12 if float(i['règle_étude_mm'])<.5 else 0)
gaps=[float(i['jeu_mm']) for i in read('contact')]
print('Jeu Y min/max',min(gaps),max(gaps))
assert len(gaps)==27 and len(read('tolerances'))==21
# Une pièce mesurée doit satisfaire les deux butées, mesure après assemblage.
for g in [.05,.1,.15]:
    # erreur combinée de centrage et mesure ±0,05, hors dilatation
    print('Pour jeu',g,'mm, hauteur assemblée max si cavité mesurée 27 mm',round(27-2*(g+.05),3))
t=read('temperatures')
assert len(t)==len(set(tuple(i[k] for k in ('arch','fonctionnement','plaque','cas')) for i in t))==48
for arch in 'RAB':
    for mode in ('charge','porté'):
        rows=[i for i in t if i['arch']==arch and i['fonctionnement']==mode]
        assert len(set(i['blindage'] for i in rows if i['plaque']=='non'))==1
        rs={i['cas']:i for i in rows if i['plaque']=='oui'}
        assert float(rs['air_max']['blindage'])>float(rs['cale_ajustée']['blindage'])
        if mode=='porté':
            assert all(float(i['peau'])>37.35 for i in rows)
            print(arch,'porté écart air maximal - cale ajustée en K, blindage peau cellule',*[round(float(rs['air_max'][k])-float(rs['cale_ajustée'][k]),4) for k in ('blindage','peau','cellule')])
