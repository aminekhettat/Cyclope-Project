import re,csv
s=open('thermique.log').read()
rows=[dict(mode=m,air=a,h=h) for m,a,h in re.findall(r'^\.step mode=(\d) amb=(\d+) h=(\d+)',s,re.M)]
for b in s.split('Measurement: ')[1:]:
 k=b.split()[0]
 for i,v in re.findall(r'^\s*(\d+)\s+([0-9.]+)',b,re.M):
  rows[int(i)-1][k]=round(float(v),2)
assert len(rows)==18 and all(len(r)==35 for r in rows)
with open('temperatures.csv','w') as f:
 w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
for r in rows:print(*(r[k] for k in 'mode air h avant300 avant1200 avantmax pcb1200 pcbmax bat1200 batmax avant3060'.split()))
