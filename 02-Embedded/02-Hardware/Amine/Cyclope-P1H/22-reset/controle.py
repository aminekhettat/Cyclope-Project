import csv,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def rows(b,n):
 r=lire(b+'H22',n)
 with open(b+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=r[0],delimiter=';',lineterminator='\n')
  w.writeheader();w.writerows(r)
 return r
s=rows('service',96)
for p in sorted(set(x['pull'] for x in s)):
 g=[x for x in s if x['pull']==p]
 print('R11',p,'ohm, PG max us, mA',max(x['pg_rise'] for x in g)*1e6,max(x['pg_sink']+x['ext_sink'] for x in g)*1e3)
 for x in g:
  v=3.6 if int(x['edge'])%2 else 3.16
  assert x['mr_low']<.25*v and x['mr_high']>.7*v and x['c_low']<.25*v and x['c_high']>.75*v
for i in range(8):
 g=[x for x in s if int(x['scene'])==i]
 def ratio(x,k):return x[k]/(3.6 if int(x['edge'])%2 else 3.16)
 print('scène',i,'GPIO0 min max, GPIO46 max, ratios VDD',round(min(ratio(x,'g0') for x in g),4),round(max(ratio(x,'g0') for x in g),4),round(max(ratio(x,'g46') for x in g),4))
c=rows('chute',108)
for k in range(2):
 for i in range(6):
  g=[x['margin']*1e6 for x in c if int(x['shape'])==i and int(x['timing'])//3==k]
  print(['UV','EN'][k],i,'marge us',round(min(g),2),round(max(g),2),'échecs',sum(v<=0 for v in g),'sur',len(g))
r=rows('reprise',36)
for x in r:
 assert x['startup']==1
 if float(x['outage'])<1e-5:
  assert x['dipped']==x['recovery']==x['finalrun']==1
 else:
  assert x['dipped']==0 and x['recovery']==1-int(x['memory'])
  assert x['finalrun']==(x['memory']=='0' or x['key']=='2')
for m in ('0','1'):
 g=[x for x in r if x['memory']==m and float(x['outage'])>=.01]
 print('mémoire',m,'retours spontanés',sum(int(x['recovery']) for x in g),'sur',len(g))
print('Creux 2 us ignorés',sum(x['dipped']==1 for x in r))
