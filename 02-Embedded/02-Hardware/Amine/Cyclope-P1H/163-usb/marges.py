from modele import *
rows=[]
for net in ('GND','V33','DOVDD'):
 z=matrix(net,157,True);p=matrix(net,157,False)
 for key in z:
  x=z[key][key]
  assert abs(1-p[key][key]/x)<.02
  rows.append([net,key,x*1000,100*abs(1-p[key][key]/x),max(abs(v-p[key][j]) for j,v in z[key].items())*1000])
c.emit('Convergence','Net Port R_mOhm Variation_pct Max_coef_delta_mOhm',rows)
samples=[]
old=c.read(src/'Marges.csv')
for i in old:
 if i['Rev']!='157':continue
 corner=i['Coin']
 temp=20 if corner=='Normal' else 70
 flex=float(i['FPC25_ohm'])*(1+.00393*(temp-25))
 args=(157,i['Profil'],int(i['TX']),3.7 if corner=='Normal' else 3.32,.4 if corner=='Resistif' else .14,temp,flex,float(i['Port_A']))
 y=c.sim(*args);x=c.sim(*args,False)
 diff=max(abs(y[j]-x[j]) for j in range(2,12))*1000
 samples.append([163,*list(i.values())[1:6],*y,diff])
assert len(samples)==144
c.emit('Marges',' '.join(old[0]),samples)
for rev in ('155','156','157'):
 prev=[i for i in old if i['Rev']==rev]
 assert all(list(i.values())[1:6]==j[1:6] for i,j in zip(prev,samples))
 print(rev,sum(int(i['Filtre']) for i in prev),max(abs(float(i[key])-j[list(i).index(key)])*1000 for i,j in zip(prev,samples) for key in i if key.endswith('_V')),sum(int(i['Filtre'])!=j[-2] for i,j in zip(prev,samples)))
print(163,sum(i[-2] for i in samples),max(i[-1] for i in samples))
