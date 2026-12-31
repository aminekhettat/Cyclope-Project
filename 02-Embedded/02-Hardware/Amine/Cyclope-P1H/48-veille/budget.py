"""Recomposer deux hypothèses distinctes de câblage, sans attribuer un gain aux fonctions non vérifiées."""
import csv
from pathlib import Path
def read(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
ac={t['repere']:t for t in read(next(Path('..').glob('37-*/pieces.csv'))) if t['variante']=='Ac'}
codes={t['code']:t for p in ('../19-monocarte','.') for t in read(p+'/catalogue.csv')}
supr='U82 U83 U84 R83 R84 R85 R89 C81 C82 C83 C85 C86 C87 R321 R87 Q301 R301 R302'.split()
assert set(supr)<=set(ac)
with open('budget.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('variante poses codes rectangles_mm2 min_USD max_USD'.split())
 for label in ('Ac','alimentation_axp','hybride','protegee','hypothese_sans_verrou'):
  data=ac.copy()
  if label!='Ac':
   for row in read(('protegee' if label.startswith('hypothese') else label)+'/occupation.csv'):
    r,c=row['ref'],row['code']
    data[r]={**codes[c],'rectangle_mm2':row['encombrement_mm2']}
  if label.startswith('hypothese'):
   for r in supr:del data[r]
  line=[label,len(data),len(set(t['code'] for t in data.values())),*[round(sum(float(t[k]) for t in data.values()),4) for k in ['rectangle_mm2','min_USD','max_USD']]]
  print(*line)
  w.writerow(line)
