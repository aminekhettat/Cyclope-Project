"""Balayage indépendant des coins, en unités SI."""
import math,csv,itertools
rows=[]
for c in [100e-9,470e-9,1e-6]:
 for u,r,s,i,l,h,t,f in itertools.product([.99,1.01],[.99,1.01],[3.16,4.8],[-1e-6,1e-6],[0,.1],[0,.1],[.6,1.2],[0,250]):
  ra=160000*u+f;rb=137000*r
  req=ra*rb/(ra+rb)
  lo=req*(l/ra+i);hi=req*((s-h)/ra+i)
  tau=req*c*t
  assert lo<.4 and hi>1.2
  # Stress au redémarrage après séjour au niveau bas, sans diode de clamp
  rise=tau*math.log((hi-lo)/(hi-1.13))
  earliest=tau*math.log((hi-lo)/(1.03-lo))
  latest=tau*math.log((hi-lo)/(.97-lo))
  # Seuil DOVDD interne de projet. R=240 ohms hypothétique et marge de 100 us
  cmax=(earliest-100e-6)/(240*math.log(2.884/.1))
  rows.append([c,u,r,s,i,l,h,t,f,lo,hi,rise,earliest,latest,cmax])
with open('dimension.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Cnom multR89 multR85 SYS Ifuite VOL perteVOH multC Rout bas haut rise_max_s off_min_s off_max_s Cmax_F'.split())
 w.writerows(rows)
for c in sorted(set(r[0] for r in rows)):
 g=[x for x in rows if x[0]==c]
 print(c,len(g),'bas max, haut min, montée max ms, maintien min/max ms, C plafond µF',*[round(f(r[i] for r in g)*m,5) for i,m,f in [(9,1,max),(10,1,min),(11,1e3,max),(12,1e3,min),(13,1e3,max),(14,1e6,min)]])
