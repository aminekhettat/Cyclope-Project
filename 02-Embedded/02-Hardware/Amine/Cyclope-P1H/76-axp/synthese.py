"""Comparer le pire écart absolu sur les deux modèles résolus indépendamment."""
import csv
with open('reference.csv') as f:rows=list(csv.DictReader(f,delimiter=';'))
def deviation(r,local):
 lo,hi=('local_min','local_max') if local else ('vmin','vmax')
 return 1000*max(3.5-float(r[lo]),float(r[hi])-3.5)
with open('sensibilite.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('L2_nH L3_nH Front_ns Pire_sans_mV Pire_avec_mV Gain_min_mV Gain_max_mV'.split())
 for a,b in [(1,1),(4,1),(8,1),(4,4),(8,4),(8,8)]:
  for t in (20,100,500):
   subset=[r for r in rows if [int(r[k]) for k in ('l2n','l3n','trns')]==[a,b,t]]
   assert len(subset)==3
   x,y=([deviation(r,q) for r in subset] for q in (False,True))
   improvements=[i-j for i,j in zip(x,y)]
   w.writerow([a,b,t,*[round(m,3) for m in (max(x),max(y),min(improvements),max(improvements))]])
print(sum(deviation(r,True)<deviation(r,False) for r in rows),'gains sur',len(rows))
