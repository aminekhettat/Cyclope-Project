import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
for nom in ('usb33',):
 lignes=lire(nom,72)
 with open(nom+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,lignes[0],delimiter=';');w.writeheader();w.writerows(lignes)
 for rev in ('0','1'):
  rows=[x for x in lignes if x['rev']==rev];assert len(rows)==36
  print(rev,[(sens,max(x['ecart'] for x in rows if x['sens']==sens)) for sens in ('0','1')])
rows=lire('vio33',96)
with open('vio33.csv','w',newline='') as f:
 w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
for rev in ('0','1'):
 a=[x for x in rows if x['rev']==rev]
 assert len(a)==48
 print(rev,max(x['drop'] for x in a),min(x['creux'] for x in a),max(x['pointe'] for x in a))
