import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
def save(n,rows):
 with open(n+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
a=lire('thermique47',264)
for r in a:
 r.update(inhibe_depart=int(r['depart']>=1.4),autorise_avant=int(r['avant']<=.4),inhibe_apres=int(r['apres']>=1.4),inhibe_fin=int(r['fin']>=1.4),inhibe_residuel=int(r['residuel']>=1.4))
for f in range(11):
 rows=[r for r in a if int(r['fault'])==f]
 assert len(rows)==24
 print(f,*[sum(r[k] for r in rows) for k in ('inhibe_depart','autorise_avant','inhibe_apres','inhibe_fin','inhibe_residuel')],round(max(r['risque'] for r in rows)*1000,3),round(max(r['grille'] for r in rows),3))
print(a[0]['chaud'],a[0]['froid'])
save('thermique47',a)
b=lire('donnees47',72)
for lot in (0,1):
 for sens in (0,1):
  s=[r for r in b if int(r['rev'])==lot and int(r['sens'])==sens]
  assert len(s)==18
  print('USB',46+lot,sens,min(r['ecart'] for r in s),max(r['ecart'] for r in s))
save('donnees47',b)
c=lire('sys47',64)
for lot in (46,47):
 s=[r for r in c if int(r['lot'])==lot]
 assert len(s)==32
 print('SYS',lot,min(r['bas'] for r in s),max(r['haut'] for r in s),max(r['perte'] for r in s),max(r['diss'] for r in s))
save('sys47',c)
