"""Rejeu bilinéaire à pas constant des circuits à résistance parallèle explicite."""
from front import coefficients,read
import numpy as np,csv,math
amp=float(read('Impulsions.csv')[0]['Amplitude_A'])
def scan(k,tr,cp,h):
 M,H=coefficients('../248-commutation/U3'+k,cp*.001)
 # À pente constante, une étape de trapèzes implicites est un opérateur linéaire.
 E=np.eye(len(H))
 G=np.linalg.solve(E-M*h/2,E+M*h/2)
 x=np.zeros(len(H));lo=1000;hi=-1000
 for span,slope in [(tr,amp/tr),(80-tr,0),(tr,-amp/tr),(320-tr,0)]:
  F=G;n=round(span/h)
  assert abs(h*n-span)<1e-8
  x[8]=slope
  q=np.empty((10,n+1));q[:,0]=x;j=1
  while j<=n:
   m=min(j,n+1-j)
   q[:,j:j+m]=F@q[:,:m]
   j*=2;F=F@F
  v=3.32+H@q
  lo=min(lo,v.min());hi=max(hi,v.max());x=q[:,-1].copy()
 assert abs(x[9])<1e-7
 return lo,hi
ref={r['Id']:r for r in read('Amortissement.csv')}
rows=[]
for h in [.01,.005,.0025,.00125]:
 for r in read('Attendus.csv'):
  a=scan(r['Carte'],float(r['Front_ns']),int(r['Cport_pF']),h)
  for tag,v in zip(['min','max'],a):
   name='pic'+r['Id']+tag;k=ref[name]
   rows.append([name,1000*h,v,1000*(v-float(k['Calcul_V'])),1000*(v-float(k['Explicite_V']))])
 print(h,max(abs(u[3]) for u in rows[-24:]),max(abs(u[4]) for u in rows[-24:]),flush=True)
with open('Pas.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Cas Pas_ps Trapezes_V Delta_exact_mV Delta_LT10ps_mV'.split());w.writerows(rows)
