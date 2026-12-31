import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
a=lire('cadence69',216)
for r in a:
 m=int(r['mode'])
 c,t,i=map(float,(r['capture'],r['tx'],r['waitamp']))
 period=c+t+.2 if m==0 else max(c+t,.2/m)
 amp=(c*.2+t*.32+(period-c-t)*i)/period
 assert abs(amp-r['moyenne'])<1e-6 and abs(1/period-r['fps'])<1e-5
 r['mAh_2h_80pct']=round(2500*amp,2)
 r['service_5Hz']=int(r['fps']>=5-1e-6)
 if r['amb']=='35' and t==.008 and (c,i) in [(.04,.06),(.015,.005),(.04,.005)]:
  print(m,c,i,round(amp*1000,2),round(r['fps'],3),round(r['pic'],2),r['mAh_2h_80pct'])
for amb in ('25','35'):
 for m in '012':
  g=[r for r in a if r['mode']==m and r['amb']==amb and r['service_5Hz']]
  print(amb,m,len(g),sum(r['pic']<37.35 for r in g),sum(r['pic']<42 for r in g))
with open('mesures.csv','w') as f:
 w=csv.DictWriter(f,a[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(a)
