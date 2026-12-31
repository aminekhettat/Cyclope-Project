import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
a=lire('arret41',96)
for r in a:
 rail=float(r['sys'])
 r.update(repos=int(r['idle']>=.7*rail),commande=int(r['active']<=.3*rail),libere=int(r['release']>=.7*rail),insertion=int(r['plug']>=.7*4.4))
for f in range(6):
 rows=[r for r in a if int(r['fault'])==f]
 assert len(rows)==16
 print(f,*[sum(r[k] for r in rows) for k in ('repos','commande','libere','insertion')],max(r['offgate'] for r in rows),max(r['active'] for r in rows))
s=lire('bus41',120)
for r in s:
 cap=float(r['capa'])+float(r['mm'])*float(r['cmm'])
 r.update(pF=cap*1e12,standard=int(r['rise']<=1e-6 and cap<=400e-12),rapide=int(r['rise']<=300e-9 and cap<=400e-12))
for cap in (40,100,150,250,400):
 rows=[r for r in s if abs(float(r['capa'])*1e12-cap)<.1]
 assert len(rows)==24
 print(cap,max(r['rise'] for r in rows)*1e9,max(r['lo'] for r in rows),sum(r['standard'] for r in rows),sum(r['rapide'] for r in rows))
for nom,rows in [('arret41',a),('bus41',s)]:
 with open(nom+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
