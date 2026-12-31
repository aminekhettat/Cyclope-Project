import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
def save(n,rows):
 with open(n+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
a=lire('thermique52',264)
for r in a:
 r.update(inhibe_depart=int(r['depart']>=1.4),autorise_avant=int(r['avant']<=.4),inhibe_apres=int(r['apres']>=1.4),inhibe_fin=int(r['fin']>=1.4),inhibe_residuel=int(r['residuel']>=1.4))
for f in range(11):
 rows=[r for r in a if int(r['fault'])==f]
 assert len(rows)==24
 print(f,*[sum(r[k] for r in rows) for k in ('inhibe_depart','autorise_avant','inhibe_apres','inhibe_fin','inhibe_residuel')],round(max(r['risque'] for r in rows)*1000,3),round(max(r['grille'] for r in rows),3))
print(a[0]['chaud'],a[0]['froid'])
save('thermique52',a)
sites=[r for r in csv.DictReader(open('surface.csv'),delimiter=';') if float(r['maille_mm'])==.015]
for banc,count in [('retour52',384),('retour52b',192)]:
 rows=lire(banc,count)
 for r in rows:
  p=sites[int(r['site'])]
  r.update(lot=p['lot'],pad=p['pad'])
  attendu=(float(r['barrel'])+float(r['slope'])*float(p['trajet_mm']))*float(r['amp'])*1e9
  assert abs(r['rebond']-attendu)<.15
 save(banc,rows)
 for i in sorted(set(int(r['site']) for r in rows)):
  group=[r for r in rows if int(r['site'])==i and int(r['amp'])==30]
  print(i,sites[i]['lot'],sites[i]['pad'],*[round(fn(r['rebond'] for r in group),2) for fn in (min,max)])
for banc in ('serie52','serie52b'):
 rows=lire(banc,36);save(banc,rows)
 print(banc,min(r['bas'] for r in rows),max(r['haut'] for r in rows),max(r['delay'] for r in rows)*1e9)
rows=lire('couplage52',96);save('couplage52',rows)
for f in (0,.1,.3,1):
 s=[r for r in rows if float(r['frac'])==f]
 print('part',f,max(r['excursion'] for r in s),max(r['reference'] for r in s))
rows=lire('marge52',36);save('marge52',rows)
for c in range(3):
 s=[r for r in rows if int(r['corner'])==c and float(r['frac'])==1]
 print('limites',c,min(r['vmax'] for r in s),max(r['vmax'] for r in s),sum(r['marge']<0 for r in s))
