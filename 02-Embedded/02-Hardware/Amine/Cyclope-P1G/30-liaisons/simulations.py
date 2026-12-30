import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
for nom in ('bat30','usb30'):
 lignes=lire(nom,72)
 with open(nom+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,lignes[0],delimiter=';');w.writeheader();w.writerows(lignes)
 for rev in ('0','1'):
  rows=[x for x in lignes if x['rev']==rev];assert len(rows)==36
  if nom=='bat30':
   print(rev,max(x['chute'] for x in rows),max(x['diss'] for x in rows),min(x['bas'] for x in rows))
   for x in rows:
    assert abs(x['chute']*float(x['pic'])-x['diss'])<1e-5
  else:
   print(rev,[(sens,max(x['ecart'] for x in rows if x['sens']==sens)) for sens in ('0','1')])
