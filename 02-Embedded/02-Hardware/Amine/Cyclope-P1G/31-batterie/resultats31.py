import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
rows=lire('distribution31',144)
with open('distribution31.csv','w') as f:
 w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
for i in range(4):
 r=[x for x in rows if int(x['rev'])==i]
 assert len(r)==36
 print(i,max(x['chute'] for x in r),min(x['bas'] for x in r),max(x['diss'] for x in r),max(x['perte33'] for x in r))
