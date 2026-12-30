from pathlib import Path
import csv
def rows(k):
 p=Path(k+'.csv')
 if not p.exists():p=Path('Mesures')/p
 return list(csv.DictReader(p.open(encoding='utf-8-sig'),delimiter=';'))
def count(k,col):return sum(float(x[col])>1 for x in rows(k))
assert len(rows('CycleV'))==27 and len(rows('Priorites'))==48
assert sum(int(r['S'])>=9 for r in rows('Priorites'))==14
assert len(rows('GPIO'))==16 and all(r['compatible']=='False' for r in rows('GPIO'))
assert count('Coupure','retour')==6 and count('Etirement','retour')==0
assert count('Etirement','relance')==24 and len(rows('Charge'))==6
for k in rows('CycleV'):
 for model in k['Modeles_partiels_du_service'].split():assert rows(model)
for name,num in [('Temoin',9),('Memoire',0)]:
 for t,v in [(.45,num),(.94,0)]:
  a=[r for r in rows('Bancs/Resultats') if r['Banc']==name and float(r['Instant_s'])==t]
  assert len(a)==9 and sum(float(x['Reprise_max_V'])>3 for x in a)==v
assert all(float(r['Maximum_apres_arret_V'])<.01 and float(r['Maximum_EN_apres_arret_V'])<=.4 for r in rows('Bancs/Cable'))
assert len(rows('DeuxHeures'))==54 and len(rows('Gestes'))==72
assert sum(r['hypothese_15_30']=='True' for r in rows('JointRevise'))==9
assert sum(r['alerte_perte']=='True' for r in rows('Silence'))==2
assert all(r['actif_fin']=='False' for r in rows('Gestes'))
assert sum(len([x for x in p.read_text().splitlines() if x.startswith('.step ')]) for p in Path('Bancs/Replay').glob('*.log'))==199
print('Contrôles des livrables et des résultats numériques réussis. Qualification physique ouverte.')
