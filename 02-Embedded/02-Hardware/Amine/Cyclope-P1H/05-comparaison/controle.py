import csv,math,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def save(n,a):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
a=lire('limiteH05',45)
for t in a:
 assert abs(float(t['kscale'])/(float(t['ri'])*float(t['tol']))-t['pinval'])<1e-5
 t['hors_plage']=int(t['pinval']<.1 or t['pinval']>3.2)
save('limiteH05',a)
for r in sorted(set(t['ri'] for t in a),key=float):
 v=[t for t in a if t['ri']==r]
 print(r,'ohms, POR total mA min max, cas hors plage',round(min(t['por'] for t in v)*1000,2),round(max(t['por'] for t in v)*1000,2),sum(t['hors_plage'] for t in v))
a=lire('maintienH05',120)
for t in a:
 x=float(t['sys'])
 t['demarrage_haut']=int(t['startup']>=.7*x)
 t['marche_haut']=int(t['run']>=.7*x)
 t['arret_bas']=int(t['requested']<=.3*x)
 t['defaut_bas']=int(t['after']<=.3*x)
 assert min(t[k] for k in ('startup','run','requested','after'))>-.01
save('maintienH05',a)
for m in range(4):
 v=[t for t in a if int(t['mode'])==m]
 print(m,'sur 30, haut démarrage, marche, injection max µA',sum(t['demarrage_haut'] for t in v),sum(t['marche_haut'] for t in v),round(max(t['inject'] for t in v)*1e6,4),'sur 15, bas demandé, bas défaut',sum(t['arret_bas'] for t in v if t['fail']=='0'),sum(t['defaut_bas'] for t in v if t['fail']=='1'))
def read(path):
 with open(path,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={t['code']:t for n in ('../02-axp/catalogue','catalogue') for t in read(n+'.csv')}
rows=[]
for nom,refs in [('R','C54313 C2682616 C2845237'),('A','C3036461 C48705347 C2845237'),('B','C6055599 C48705347 C2682616 C2845237')]:
 items=[codes[c] for c in refs.split()]
 assert all(t['lu']==t['attendu'] and t['etat']=='InStock' for t in items)
 row=dict(variante=nom,codes=refs,puces=' '.join(t['lu'] for t in items),quantite=len(items))
 for k in ('min_USD','max_USD'):row[k]=round(sum(float(t[k]) for t in items),4)
 print(row)
 rows.append(row)
save('coeurs',rows)
