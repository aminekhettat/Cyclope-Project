"""Recherche de conditions nécessaires sur les inductances et une vitesse de commutation."""
from calcul import *
def floor(k,cp,scale,fall):
 return first(k,cp,4.4,fall,scale=scale)[0]
rows=[];cases=[]
for k in net:
 for cp in [10,50,100,300,500]:
  for test,axis,lower,upper in [('Cuivre',lambda s:floor(k,cp,s,5),.01,1),('Front',lambda s:floor(k,cp,1,s),3,20)]:
   inputs=np.linspace(lower,upper,41)
   vals=[axis(s) for s in inputs]
   sign=1 if test=='Cuivre' else -1
   for x,y in zip(inputs,vals):cases.append([k,cp,test,x,y])
   for limit in [5.5,6.]:
    # Seule la frontière locale encerclée par les points adjacents est rapportée.
    edges=[(x,y) for x,y,u,v in zip(inputs,inputs[1:],vals,vals[1:]) if sign*(u-limit)<=0<sign*(v-limit)]
    if not edges:
     rows.append([k,cp,test,limit,None,None,0,min(vals),max(vals)])
     continue
    for lo,hi in edges:
     for step in range(32):
      mid=.5*(lo+hi)
      if sign*(axis(mid)-limit)<=0:lo=mid
      else:hi=mid
     assert abs(axis(lo)-limit)<1e-8
     scale,fall=(lo,5) if test=='Cuivre' else (1,lo)
     rows.append([k,cp,test,limit,lo,first(k,cp,4.4,fall,scale=scale)[1],len(edges),min(vals),max(vals)])
m.save('Objectifs','Carte Cport_pF Parametre Limite_V Seuil Leq_nH Franchissements VIN_min_V VIN_max_V',rows)
m.save('Balayage','Carte Cport_pF Parametre Valeur VIN_V',cases)
for k in net:
 for name in ('Cuivre','Front'):
  t=[r[4] for r in rows if r[0]==k and r[2]==name and r[3]==5.5]
  print(k,name,min(t),max(t))
