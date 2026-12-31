"""Consolider les mesures sur le banc de commande et les trois contrôles de régression."""
import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
def save(n,rows):
 with open(n+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
a=lire('sccb50',160)
for r in a:r.update(montee_ns=max(r['ta'],r['tb'])*1e9)
for acc in (0,1):
 s=[r for r in a if int(r['acc'])==acc]
 print('acc',acc,'VOL',max(r['vol_a'] for r in s),max(r['vol_b'] for r in s),'ns',*[round(max(r['montee_ns'] for r in s if abs(float(r['load'])*1e12-cap)<1),1) for cap in (25,50,100,200,400)])
save('sccb50',a)
b=lire('repos50',128)
for r in b:
 for t in ['1','8']:r['marge'+t]=min(r['p'+t]-2,.8-r['r'+t])
for ext in (10000,2200):
 for wet in (1e9,1e5,22e3,10e3):
  s=[r for r in b if float(r['ext'])==ext and float(r['wet'])==wet]
  assert len(s)==16
  print(ext,wet,round(max(x['imax'] for x in s)*1000,3),*[(sum(r[k]<0 for r in s),round(min(r[k] for r in s),4)) for k in ('marge1','marge8')])
save('repos50',b)
bits=list(csv.DictReader(open('bits.csv'),delimiter=';'))
c=lire('donnees50',216)
for r in c:r['bit']=bits[int(r['rev'])]['bit']
save('donnees50',c)
for mhz in (10,20,40):
 s=[r for r in c if int(r['mhz'])==mhz]
 print(mhz,*[round(min(x[k] for x in s)*1e9,3) for k in ['setup','hold']])
d=lire('fronts50',192)
for r in d:r['net']=['PCLK','HREF','VSYNC'][int(r['rev'])]
save('fronts50',d)
for n in ('PCLK','HREF','VSYNC'):
 for serie in (0,22,33):
  s=[r for r in d if r['net']==n and abs(float(r['rs'])-serie)<1]
  print(n,serie,round(min(r['low'] for r in s),3),round(max(r['high'] for r in s),3),round(max(r['delay'] for r in s)*1e9,3))
e=lire('cuivre50',48)
save('cuivre50',e)
for lot in (49,50):
 s=[r for r in e if int(r['lot'])==lot]
 print('plans',lot,*[round(max(r[k] for r in s)*1000,4) for k in ['pertebat','perteio','pbat']])
