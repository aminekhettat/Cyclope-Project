import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
def save(n,rows):
 with open(n+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
a=lire('thermique54',576)
for r in a:
 r.update(inhibe_depart=int(r['depart']>=1.4),autorise_avant=int(r['avant']<=.4),inhibe_apres=int(r['apres']>=1.4),inhibe_fin=int(r['fin']>=1.4),inhibe_residuel=int(r['residuel']>=1.4))
print("Défaut | inhibition départ | autorisation avant | inhibition après, fin, retrait | durée max CE_N bas (ms) | grille max (V)")
for f in range(16):
 rows=[r for r in a if int(r['fault'])==f]
 assert len(rows)==36
 print(f,*[sum(r[k] for r in rows) for k in ('inhibe_depart','autorise_avant','inhibe_apres','inhibe_fin','inhibe_residuel')],round(max(r['risque'] for r in rows)*1000,3),round(max(r['grille'] for r in rows),3))
print(a[0]['chaud'],a[0]['froid'])
save('thermique54',a)
for i in [0,5,10,11,12,13,14,15]:
 rows=[r for r in a if int(r['fault'])==i]
 print(i,*[(k,round(min(r[k] for r in rows),3),round(max(r[k] for r in rows),3)) for k in ['vcfin','vmax','grille']])
b=lire('reprise54',32)
save('reprise54',b)
for v in ('4.75','5','5.25','5.5'):
 print(v,'retour bloqué',sum(x['retour']>.5 for x in b if x['stable']==v),'/8')
c=lire('marge54',240)
save('marge54',c)
print("Amplitude aval (V) | durée (µs) | VCOMP max (V) | cas >5,5 et >6 V sur 16")
for v in ('4.4','5.25','6.05','9','20'):
 for us in (1,10,100):
  z=[r for r in c if r['haut']==v and round(float(r['duree'])*1e6)==us]
  assert len(z)==16
  print(v,us,'µs',round(max(r['vmax'] for r in z),4),*[sum(r['vmax']>u for r in z) for u in (5.5,6)])
print('vcmin',min(r['debut'] for r in c),'gate libre min',min(r['gmin'] for r in c if r['bloc']=='0'))
assert all(x['retour']<.5 for x in b if float(x['stable'])<=5.25)
assert all(x['vmax']<5.5 for x in c if float(x['haut'])<=6.05)
assert all(x['inhibe_fin'] for x in a if int(x['fault']) in (1,2,3,5,11,12))
assert sum(not x['inhibe_fin'] for x in a if int(x['fault'])==10)==8
