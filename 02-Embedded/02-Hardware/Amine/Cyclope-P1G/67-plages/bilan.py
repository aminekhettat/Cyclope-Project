import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
def read(n,k):
 g=lire(n+'67',k)
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,g[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(g)
 return g
def bornes(g,k):
 a=[float(x[k]) for x in g]
 return round(min(a),5),round(max(a),5)
s=read('seuil',192)
c=list(csv.DictReader(open('coins.csv'),delimiter=';'))
assert len(c)==2048 and all(None not in x for x in c)
for i,l in enumerate('AB'):
 g=[x for x in c if x['face']==l]
 print(l,'coins',*[bornes(g,k) for k in ('chaud_C','froid_C','chaud_V','ouvert_V')])
 for rf in sorted(set(x['rf'] for x in s)):
  y=[x for x in s if x['rf']==rf and int(x['voie'])==i]
  print(l,rf,bornes(y,'degres'))
for v in ('2.7','2.9'):
 low=min(float(x['chaud_V']) for x in c if x['face']=='B' and x['alimentation']==v)
 high=max(float(x['ouvert_V']) for x in c if x['face']=='A' and x['alimentation']==v)
 print(v,'marge V',low-high)
 assert low>high
q=read('pont',120)
for j in range(5):
 print(j,'pont sans alarme',[(x['rp']) for x in q if int(x['incident'])==j and x['vf']=='2.7' and x['alarme']<.5])
for x in q:
 ga=1/100000;gb=1/10000;gp=1/float(x['rp'])
 j=int(x['incident'])
 a1=ga+gp+1/({1:5000,3:1e9}.get(j,10000))
 a2=gb+gp+1/({2:5000,4:1e9}.get(j,10000))
 va=(ga*a2+gb*gp)/(a1*a2-gp*gp)
 vb=(gb*a1+ga*gp)/(a1*a2-gp*gp)
 assert abs(x['va']/float(x['vf'])-va)<1e-5 and abs(x['vb']/float(x['vf'])-vb)<1e-5
 assert (x['alarme']<.5)==(10/167<va<57/167 and 100/257<vb<200/257)
a=read('fils',396)
for t in range(22):
 g=[x for x in a if int(x['test'])==t]
 print(t,*(sum(x['fin']>1 for x in g if int(x['phase'])==j) for j in range(3)),round(max(x['mrbas'] for x in g),3),round(max(x['reprise'] for x in g),3))
b=read('delai',288)
for i in '01':
 for r in sorted(set(x['rleak'] for x in b)):
  g=[x for x in b if x['rleak']==r and x['voie']==i]
  print('fuite',i,r,len(g),sum(x['alarme']<.3*float(x['sys']) for x in g),max(x['manque'] for x in g)*1e6)
assert all(x['retour']>.7*float(x['sys']) for x in b)
for x in a:
 t=int(x['test']);phase=int(x['phase'])
 assert x['debut']<.1
 if t in (0,10,11,12,15):
  assert x['fin']>1.8
 else:
  assert max(x[k] for k in ('arret','fin','reprise'))<.1
  assert x['avant']>1.8 if phase==2 else x['avant']<.1
assert all(x['alarme']<.3*float(x['sys']) for x in b)
for i,l in enumerate('AB'):
 a1=bornes([x for x in c if x['face']==l],'chaud_C')
 a2=bornes([x for x in s if x['rf']=='1000000000000' and int(x['voie'])==i],'degres')
 assert max(abs(u-v) for u,v in zip(a1,a2))<.001
for rev,branches in [(66,[188,188,200,200]),(67,[167,257,110,20])]:
 ua=2800*sum(1/x for x in branches)
 print(rev,'µA passifs 25 °C',round(ua,2),'mAh/j',round(ua*.024,3))
e=read('erreur',36)
for v in ['0','1']:
 for lot in ['66','67']:
  g=[x['deg'] for x in e if x['voie']==v and x['lot']==lot and x['alarme']<.5]
  print(v,lot,'températures sans alarme',g)
  if lot=='67':assert g==['0','20','25','35']
