import csv
from pathlib import Path
def read(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
ac={t['repere']:t for t in read(next(Path('..').glob('37-*/pieces.csv'))) if t['variante']=='Ac'}
codes={t['code']:t for path in ('../19-monocarte','../24-front','../27-logique','../32-preavis','.') for t in read(path+'/catalogue.csv')}
with open('budget.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('variante poses codes rectangles_mm2 min_USD max_USD'.split())
 for label,base in [('Ac',None),('H34','../34-memoire'),('H47NOR','nor'),('H47NAND','nand'),('H47direct','direct'),('H47serie','serie')]:
  data=ac.copy()
  if base:
   for row in read(base+'/occupation.csv'):
    r,c=row['ref'],row['code']
    if r in data and r!='R11':
     assert data[r]['code']==c,(r,c,data[r]['code'])
     continue
    data[r]={**codes[c],'rectangle_mm2':row['encombrement_mm2']}
  line=[label,len(data),len(set(t['code'] for t in data.values())),*[round(sum(float(t[k]) for t in data.values()),4) for k in ['rectangle_mm2','min_USD','max_USD']]]
  print(*line)
  w.writerow(line)
