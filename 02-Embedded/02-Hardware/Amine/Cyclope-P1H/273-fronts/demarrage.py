"""Premier appel avec rampe issue de V/L à partir d’un courant de bobine nul."""
from pathlib import Path
src=Path('intervalle.py').read_text()
exec(src[:src.index('rows=[]')])
from scipy.linalg import expm
def pulse(k,vs,cp,fall,dt):
 rise=470*amp/vs
 M,H=coefficients('../248-commutation/U3'+k,cp*.001)
 x=np.zeros(10)
 high=-np.inf;low=np.inf;t=0
 for span,slope in [(rise,amp/rise),(fall,-amp/fall),(160.,0.)]:
  n=math.ceil(span/dt);h=span/n
  x[8]=slope
  F=expm(M*h);q=np.empty((10,n+1));q[:,0]=x;j=1
  while j<=n:
   m=min(j,n+1-j)
   q[:,j:j+m]=F@q[:,:m]
   j*=2;F=F@F
  v=vs+H@q
  if v.max()>high:high=v.max();th=t+v.argmax()*h
  low=min(low,v.min());t+=span;x=q[:,-1].copy()
 assert abs(x[9])<1e-8
 return rise,low,high,th
rows=[]
for k in ['H227','V1','V2']:
 for vs in (3.2,3.32,4.4):
  for cp in [0,10,50,100,300,500]:
   for fall in [.125,2.,5.,10.,20.]:
    a=pulse(k,vs,cp,fall,.02);b=pulse(k,vs,cp,fall,.01)
    rows.append([k,vs,cp,fall,*b,max(abs(a[i]-b[i]) for i in [1,2])])
with open('Demarrage.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Carte Source_V Cport_pF Descente_ns Montee_ns Min_V Max_V Tpic_ns Delta_V'.split());w.writerows(rows)
for k in ['H227','V1','V2']:
 for vs in (3.32,4.4):
  print(k,vs,[round(max(r[6] for r in rows if r[:2]==[k,vs] and r[3]==fall),4) for fall in (2,5,10,20)])
