"""Recherche sur tous les écarts de 20 à 200 ns à un pas fixé."""
from pathlib import Path
from scipy.ndimage import maximum_filter1d,minimum_filter1d
src=Path('front.py').read_text()
exec(src[:src.index(' results=[]')]+''' return plus,minus
''')
amp=float(read('Impulsions.csv')[0]['Amplitude_A'])
def scan(k,cp,tr,dt):
 u,v=solve('../248-commutation/U3'+k,cp,tr,dt)
 assert np.array_equal(u,v)
 s=4.4;z=u*amp
 # t = temps depuis le départ du premier front, tau depuis le second.
 # Pour chaque tau, maximiser z(t) sur [tau+20, tau+200].
 l=round(20/dt);h=round(200/dt);w=h-l+1
 def extrema(sign):
  a=z*sign
  opt=maximum_filter1d(a,size=w,mode='constant',cval=-np.inf)
  m=l+w//2
  d=opt[m:]-a[:len(a)-m]
  # Les dernières fenêtres partielles sont calculées par maximum suffixe.
  end=np.maximum.accumulate(a[::-1])[::-1]
  tau=np.arange(len(d),len(a)-l)
  d=np.r_[d,end[tau+l]-a[tau]]
  j=d.argmax()
  i=j+l+np.argmax(a[j+l:j+h+1])
  assert abs(a[i]-a[j]-max(d))<1e-10
  before=a[:h].max()
  if before>d[j]:return s+sign*before,200.,a[:h].argmax()*dt
  return s+sign*d[j],(i-j)*dt,i*dt
 return [*extrema(1),*extrema(-1)]
rows=[]
for k in ('H227','V1','V2'):
 for tr in (10.,20.):
  for cp in (10,25,50,75,100,125,150,175,200,250,300,350,400,450,500):
   rough=scan(k,cp,tr,.02);fine=scan(k,cp,tr,.01)
   rows.append([k,tr,cp,*fine,max(abs(fine[j]-rough[j]) for j in (0,3))])
  p=max((r for r in rows if r[:2]==[k,tr]),key=lambda r:r[3])
  print(p,flush=True)
with open('Decalage.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Carte Front_ns Cport_pF Max_V Ecart_max_ns T_max_ns Min_V Ecart_min_ns T_min_ns Delta_V'.split());w.writerows(rows)
