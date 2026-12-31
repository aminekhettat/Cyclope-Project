"""Contrôler la matrice LTspice sans dériver les attentes des mesures."""
from pathlib import Path
import csv,sys,itertools
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
n='cycleH09'
assert not any(x in Path(n+'.log').read_text().lower() for x in ('warning','error:','failed'))
rows=lire(n,48)
assert {tuple(int(r[k]) for k in ('mode','edge','hold')) for r in rows}==set(itertools.product(range(4),range(-1,2),range(4)))
for r in rows:
 m,e,h=[int(r[k]) for k in ('mode','edge','hold')]
 fast=(797,890,975)[e+1]/(3333,3300,3267)[e+1]
 threshold=[fast*(.027,.033,.040)[1+e],fast*(.09,.1,.11)[1+e],.125,(.02,.03,.04)[e+1]][m]
 restart=[4.06,4.10,4.14][e+1] if m<2 else 4.1
 assert abs(r['threshold']-threshold)<1e-6 and abs(r['restart']-restart)<1e-5
 test=dict(lowbat=False,t110=m==2 and h==0,t31=h==0 and .031<threshold,t12=h==0 and .012<threshold,t4=h==0,clearloop=h<2,dip=h<2 and restart<4.08,deep=False,again=h<2,gone=False,back=h!=2)
 for k,v in test.items():
  assert abs(r[k]-int(v))<.001,(r,k,v)
 r['cas']=('R100','R500','A','B')[m]
with open(n+'.csv','w') as f:
 w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
for m in ('R100','R500','A','B'):
 g=[r for r in rows if r['cas']==m]
 print(m,'mA',sorted(set(round(r['threshold']*1e3,3) for r in g)),'terminé à 31 mA sans limitation',sum(r['t31']>.5 for r in g),'/3')
print(len(rows),'scénarios',len(test)*len(rows),'états vérifiés')
import math
n='sondeH09'
assert not any(x in Path(n+'.log').read_text().lower() for x in ('warning','error:','failed'))
rows=lire(n,128)
assert {(int(r['topology']),int(r['index'])) for r in rows}==set(itertools.product(range(4),range(32)))
for r in rows:
 m,i=int(r['topology']),int(r['index'])
 p,h,l,z,b=[1 if i & (1<<j) else -1 for j in (4,3,2,1,0)]
 top=[5230,10000,10000,10000][m]*(1+.01*h)
 bot=[30100,1e12,1e12,100000][m]*(1+.01*l)
 assert abs(r['check']-1/(1+top/bot+top/(10000*(1+.01*z))))<.0001
 if m>=2:
  for key,f in [('cold',.733+.005*p),('hot',.344-.005*p),('warm',.448)]:
   rn=top/(1/f-1-top/bot)
   T=1/(1/298.15+math.log(rn/(10000*(1+.01*z)))/(3950*(1+.01*b)))-273.15
   assert abs(T-r[key])<.01,(key,T,r)
 r['dans_fenetre_0_45']=int(r['cold']>=0 and r['hot']<=45)
with open(n+'.csv','w') as f:
 w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
for m in range(4):
 g=[r for r in rows if int(r['topology'])==m]
 print('TS',m,*[(k,round(min(r[k] for r in g),2),round(max(r[k] for r in g),2)) for k in ('cold','warm','hot')],sum(r['dans_fenetre_0_45'] for r in g),'/32')
# Statique, palier H06. Les valeurs sont des estimations avant action des boucles.
with open('../06-aluminium/charge.csv') as f:
 loads=[r for r in csv.DictReader(f,delimiter=';') if r['arch']=='B' and r['i']=='0.32']
assert len(loads)==256
out=[]
for m in range(4):
 g=[r for r in rows if int(r['topology'])==m]
 for x in loads:
  temp=float(x['Tcellule'])
  out.append({**x,'topologie':m,'suspension_possible':int(temp>=min(r['hot'] for r in g)),'suspension_tous':int(temp>=max(r['hot'] for r in g)),'reduction_au_seuil_typ_possible':int(temp>=min(r['warm'] for r in g))})
 for amb in ['25','35']:
  sub=[r for r in out if r['topologie']==m and r['amb']==amb]
  print(m,amb,'°C',len(sub),'cas, seuil WARM typ possiblement atteint',sum(r['reduction_au_seuil_typ_possible'] for r in sub),'HOT possible',sum(r['suspension_possible'] for r in sub),'HOT tous',sum(r['suspension_tous'] for r in sub))
with open('croisement.csv','w') as f:
 w=csv.DictWriter(f,out[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(out)
