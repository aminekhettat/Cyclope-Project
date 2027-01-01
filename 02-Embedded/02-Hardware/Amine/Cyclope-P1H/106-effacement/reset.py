"""Tester les deux localisations du superviseur en utilisant les traces terminées."""
from controle import save,csv,math,Path
import itertools,sys,struct
rows=[]
for file in ('07-conversion/formes','97-pointe/formes','99-pointe-haute/formes','101-croisement/coin0H101','101-croisement/coin2H101'):
 with open('../'+file+'.csv') as stream:
  data=list(csv.DictReader(stream,delimiter=';'))
 for test in sorted(set(x['test'] for x in data)):
  a=[r for r in data if r['test']==test and int(r['debut_us'])>=530]
  assert len(a)==230
  for node,limit in itertools.product(('esp','out'),(3.,3.08,3.15)):
   low=[float(r['V('+node+')_min']) for r in a]
   high=[float(r['V('+node+')_max']) for r in a]
   under=[x<limit for x in low]
   seq=max([0]+[len(list(g)) for k,g in itertools.groupby(under) if k])
   rows.append(dict(source=file,test=test,noeud=node,seuil=limit,Vmin=min(low),marge_mV=round(1000*(min(low)-limit),3),tranches_touchees=sum(under),suite_max=seq,tranches_entieres=sum(x<limit for x in high)))
save('reset',rows)
if len(sys.argv)>1:
 out=[]
 for c in (0,2):
  p=Path(sys.argv[1])/f'coin{c}H101.raw'
  assert p.with_suffix('.cir').read_bytes()==Path('../101-croisement',p.with_suffix('.cir').name).read_bytes()
  h,b=p.read_bytes().split('Binary:\n'.encode('utf-16le'))
  names=[x.split()[1] for x in h.decode('utf-16le').splitlines() if x.startswith('\t')]
  data=[(abs(t)*1e6,*v) for t,*v in struct.iter_unpack('<d9f',b) if abs(t)>=.000530]
  assert abs(data[-1][0]-760)<.001
  for node,limit in itertools.product(('esp','out'),(3.,3.08,3.15)):
   k=names.index('V('+node+')')
   assert min(data[0][k],data[-1][k])>limit
   crossings=[x[0]+(limit-x[k])*(y[0]-x[0])/(y[k]-x[k]) for x,y in zip(data,data[1:]) if (x[k]<limit)!=(y[k]<limit)]
   assert len(crossings)%2==0
   spans=[b-a for a,b in zip(crossings[::2],crossings[1::2])]
   out.append(dict(cas=c,noeud=node,seuil=limit,creux=len(spans),max_us=round(max([0]+spans),6),total_us=round(sum(spans),6)))
 save('passages',out)
r=[]
for R,C in itertools.product((1,6,33),(16,44)):
 t=R*C*math.log(3/2)
 r.append(dict(R=R,C=C,temps_3V_2V_us=round(t,4),reste_apres_20us=round(t-20,4)))
save('delais',r)
