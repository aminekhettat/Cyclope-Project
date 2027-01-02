"""Reconstituer l'impulsion d'entrée à partir de la tension et des courants archivés."""
from pathlib import Path
src=Path('demarrage.py').read_text()
exec(src[:src.index('rows=[]')])
from scipy.linalg import expm
from functools import lru_cache
def col(k):return np.array(a['v'][:,indices[k]],float)
d={l.split()[0]:l.split()[1:] for l in c.decode().splitlines() if l and not l.startswith(('*','.'))}
assert d['Lsrc'][:3]==['src','vin','20n']
Rs=float(d['Lsrc'][3].split('=')[1])
refs=['C7','C5','C6']
L=np.diag([float(d['L'+r][2][:-1]) for r in refs])
C=np.array([float(d[r][2][:-1]) for r in refs])
for i,r in enumerate(refs):
 assert d[r][3]=='Rser=20m' and d['L'+r][1]=='vin'
 for j,q in enumerate(refs[:i]):
  L[i,j]=L[j,i]=np.sqrt(L[i,i]*L[j,j])*float(d['K'+r+'_'+q][2])
Y=np.linalg.inv(L);Leq=1/(Y.sum()+1/20)
# État des trois courants positifs vers VIN, trois tensions relatives, VIN et pente de VIN.
M=np.zeros((8,8));M[:3,:3]=-.02*Y;M[:3,3:6]=Y;M[:3,6]=-Y.sum(axis=1)
M[3:6,:3]=-np.diag(1/C)
M[6,7]=1
@lru_cache(maxsize=2048)
def transition(dt):return expm(M*dt)
vin=col('V(vin)');source=-col('I(Vsys)');il=col('I(L1)');ref=col('V(src)')
assert np.allclose(ref,3.32,atol=1e-5)
ts=t*1000
idx=np.argmax(vin[:np.searchsorted(t,500)])
print('pic',idx,ts[idx],'Leq',Leq)
result=[];traces=[]
for start in [280.,300.,307.]:
 i=np.searchsorted(t,start)
 assert abs(vin[i]-3.32)<.001 and abs(source[i])<.001,(i,vin[i],source[i])
 x=np.zeros(8);x[6]=vin[i]-ref[i]
 rows=[]
 while i<len(t)-1 and ts[i]<ts[idx]+5:
  j=i+1;dt=ts[j]-ts[i]
  x[7]=(vin[j]-vin[i])/dt
  x=transition(dt)@x
  x[6]=vin[j]-ref[j]
  if ts[i]>=ts[idx]-4:
   delta=20*(source[j]-source[i])
   integ=dt*(ref[j]+ref[i]-vin[j]-vin[i]-Rs*(source[j]+source[i]))/2
   rows.append([j,(ts[j]-ts[idx])*1000,vin[j],source[j],*x[:3],source[j]+sum(x[:3]),il[j],delta,integ])
  i=j
 data=np.array(rows)
 def select(ps):return data[np.argmin(abs(data[:,1]-ps))]
 lo=select(-115);hi=select(110)
 window=data[(data[:,1]>lo[1])&(data[:,1]<=hi[1])]
 delta=window[:,9].sum();vs=window[:,10].sum()
 print(start,lo[1],hi[1],lo[7],hi[7],delta,vs,len(data))
 result.append([start,Leq,lo[1],hi[1],lo[7],hi[7],lo[8],hi[8],delta,vs,abs(vs/delta-1)])
 traces.append(data)
assert max(np.max(abs(a[:,7]-traces[0][:,7])) for a in traces)<.001
for title,header,rows in [('Impulsion','Indice Temps_ps VIN_V Isource_A IC7_A IC5_A IC6_A Iport_A IL1_A DeltaFlux_Vns Integrale_Vns',traces[0]),('Flux','Depart_us Leq_nH Debut_ps Fin_ps Iport_debut_A Iport_fin_A IL1_debut_A IL1_fin_A DeltaFlux_Vns Integrale_Vns Erreur_relative',result)]:
 with open(src.stem+'-'+title+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(header.split());w.writerows(rows)
