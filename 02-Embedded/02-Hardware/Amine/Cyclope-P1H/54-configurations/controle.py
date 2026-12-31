from pathlib import Path
import sys,csv,re
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def cases(n,count):
 s=Path(n+'H54.log').read_text()
 assert 'Total elapsed time' in s and not re.search('error:|failed|not found|singular matrix',s,re.I)
 return lire(n+'H54',count)
def save(n,data):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=data[0],delimiter=';',lineterminator='\n')
  w.writeheader()
  w.writerows(data)
a=cases('service',96)
for r in a:
 v=3.6 if int(r['corner'])%2 else 3.
 r['marge_touche_V']=round(min(r['up']-.75*v,.25*v-r['down']),5)
 r['marge_serie_V']=round(.25*v-max(r['up'],r['down']) if r['fixture']=='2' else min(r['up'],r['down'])-.75*v,5)
 r['courant_mA']=round(1000*abs(r['txi']),5)
save('service',a)
for b in range(3):
 for f in range(4):
  g=[r for r in a if int(r['bridge'])==b and int(r['fixture'])==f]
  assert len(g)==8
  print(b,f,min(r['marge_touche_V'] for r in g),min(r['marge_serie_V'] for r in g),max(r['courant_mA'] for r in g))
u=cases('uart',18)
for r in u:
 v=3.6 if int(r['corner'])%2 else 3.
 r['marge_V']=round(min(r['high']-.75*v,.25*v-r['low']),5)
 r['descente_us']=round(1e6*r['fall']-1,5)
 r['montee_us']=round(1e6*r['rise']-9.68,5)
 assert r['marge_V']>0 and max(r['descente_us'],r['montee_us'])<4.34
save('uart',u)
print('uart',min(r['marge_V'] for r in u),max(r['descente_us'] for r in u),max(r['montee_us'] for r in u))
a=cases('b2',96)
for r in a:
 v=3.6 if int(r['corner'])%2 else 3.
 r['marge_bas_V']=round(.25*v-r['down'],6)
 r['marge_haut_V']=round(r['up']-.75*v,6)
save('b2',a)
for b in range(3):
 for f in range(4):
  g=[r for r in a if int(r['bridge'])==b and int(r['fault'])==f]
  print('B2',b,f,min(r['marge_bas_V'] for r in g),min(r['marge_haut_V'] for r in g))
c=cases('conflit',96)
for r in c:
 v=3.6 if int(r['corner'])%2 else 3.
 r['marge_serie_V']=round(.25*v-max(r['up'],r['down']) if r['fixture']=='2' else min(r['up'],r['down'])-.75*v,5)
 r['courant_mA']=round(1000*abs(r['txi']),5)
save('conflit',c)
for f in range(4):
 g=[r for r in c if int(r['bridge'])==1 and int(r['fixture'])==f]
 print('Conflit',f,min(r['marge_serie_V'] for r in g),max(r['courant_mA'] for r in g))
v=cases('tempo',18)
for r in v:
 supply=3.6 if int(r['corner'])%2 else 3.
 r['marge_V']=round(min(r['high']-.75*supply,.25*supply-r['low']),5)
 assert r['marge_V']>0
save('tempo',v)
print('Temps UART service',max(x['fall']*1e6-1 for x in v if x['bridge']=='2'),max(x['rise']*1e6-9.68 for x in v if x['bridge']=='2'))
a=cases('robuste',96)
for r in a:
 v=3.6 if int(r['corner'])%2 else 3.
 r['marge_bas_V']=round(.25*v-r['down'],6)
 r['marge_haut_V']=round(r['up']-.75*v,6)
save('robuste',a)
for b in range(3):
 g=[r for r in a if int(r['bridge'])==b]
 print('Robuste',b,min(r['marge_bas_V'] for r in g),min(r['marge_haut_V'] for r in g),max(r['sw'] for r in g))
 if b==1:assert min(min(r['marge_bas_V'],r['marge_haut_V']) for r in g)>.1
c=cases('mode',96)
for r in c:
 v=3.6 if int(r['corner'])%2 else 3.
 r['marge_serie_V']=round(.25*v-max(r['up'],r['down']) if r['fixture']=='2' else min(r['up'],r['down'])-.75*v,5)
 r['courant_mA']=round(1000*abs(r['txi']),5)
save('mode',c)
for f in range(1,4):
 for b in (1,2):
  g=[r for r in c if int(r['bridge'])==b and int(r['fixture'])==f]
  print('Mode',b,f,min(r['marge_serie_V'] for r in g),max(r['courant_mA'] for r in g))
  if b==2:assert min(r['marge_serie_V'] for r in g)>0
v=cases('front',18)
for r in v:
 supply=3.6 if int(r['corner'])%2 else 3.
 r['marge_V']=round(min(r['high']-.75*supply,.25*supply-r['low']),5)
 assert r['marge_V']>0
save('front',v)
print('Temps UART final',max(x['fall']*1e6-1 for x in v if x['bridge']=='2'),max(x['rise']*1e6-9.68 for x in v if x['bridge']=='2'))
