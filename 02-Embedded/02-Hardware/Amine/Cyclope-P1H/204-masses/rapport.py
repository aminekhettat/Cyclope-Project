from pathlib import Path
import csv
rows=[]
for file in Path('.').glob('Essai-*.csv'):
 with file.open() as f:
  head,r=csv.reader(f,delimiter=';')
  rows.append(list(map(float,r)))
assert len(rows)==len(set(tuple(r[:3]) for r in rows))==14
table=sorted(rows)
for r in table:
 if r[2]==.0625:
  other,=[s for s in rows if s[:2]==r[:2] and s[2]==.125]
  print('Comparaison en µV',r[0],max(abs(u-v) for u,v in zip(r[3:8],other[3:8])))
 assert abs(r[-1]-35)<1e-5
 print(int(r[0]),r[1],r[2],*(round(r[i],3) for i in [6,7,10,11]))
with open('Bilan.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(head);w.writerows(table)
