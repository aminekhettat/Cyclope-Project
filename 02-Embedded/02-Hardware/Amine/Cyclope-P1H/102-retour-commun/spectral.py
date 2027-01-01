"""Contrôle indépendant. Calcul des lignes sans pertes par matrices ABCD et loi des nœuds."""
import math
from mesures import *
def modele(r,l,freq=24,edge=1):
 # 131,072 ns, après le cycle on conserve les niveaux initiaux.
 t=np.arange(65536 if freq==24 else 131072)*.002
 s=2j*np.pi*np.fft.rfftfreq(len(t),2e-12)
 P=1000/freq
 def ramp(a):return np.clip((t-a)/edge,0,1)
 data=2.52*(ramp(2)-ramp(2+P))
 clk=2.52*(-ramp(2)+ramp(2+P/2)+ramp(2+1.5*P)-ramp(2+P))
 zero=np.zeros(len(s))
 d=np.fft.rfft(data);p=np.fft.rfft(clk)
 u={};y={};h={}
 for k,length in routes.items():
  u[k]=p if k=='pclk' else d if k.startswith('d') else zero
  w=s*(126+length*6)*1e-12
  a=np.cosh(w);b=np.sinh(w)
  load=s*10e-12
  i=b/55+a*load
  h[k]=1/(a+55*b*load+r*i)
  y[k]=i*h[k]
 z=.04+(1e-6 if not l else l*s*1e-9)
 g=-z*sum(y[k]*u[k] for k in routes)/(1+z*sum(y.values()))
 out={k:(2.66 if k in ('href','pclk') else .14)+np.fft.irfft(h[k]*(u[k]+g)) for k in routes}
 out['g']=np.fft.irfft(g)
 return t,out
if __name__=='__main__':
 t,w=read(Path(sys.argv[1])/'finH102.raw',True)
 rows=[];sens=[]
 for j,r,l in cases():
  x,v=modele(r,l)
  for n,a in v.items():
   y=w['g'+str(j) if n=='g' else n+'x'+str(j)]
   err=np.interp(t,x,a)-y
   rows.append(dict(cas=j,ligne=n,ecart_max_mV=1000*max(abs(err)),rms_mV=1000*math.sqrt(np.mean(err**2))))
  for rail in (2.7,2.8):
   for f in (.9,.95,1):
    # Fenêtre fixe de 4 ns après la commande montante idéale de PCLK.
    hi=[];lo=[];clock=[]
    for bit,launch in [(1,22.833333),(0,64.5)]:
     mask=(x>=launch)&(x<=launch+4)
     for n,a in v.items():
      if n=='g':continue
      if n=='pclk':
       clock.append(min(a[(x>=launch+4)&(x<=launch+6)]));continue
      if n=='href' or (n.startswith('d') and bit):hi.append(min(a[mask]))
      else:lo.append(max(a[mask]))
    def amp(q):return rail*(.5+(q-1.4)*(2*f-1)/2.52)
    sens.append(dict(cas=j,R_ohm=r,L_nH=l,VIO=rail,VOH=f,haut_min=amp(min(hi)),bas_max=amp(max(lo)),
     PCLK_haut=amp(min(clock)),marge_haut_mV=1000*(amp(min(hi))-.75*3.465),
     marge_bas_mV=1000*(.25*3.094-amp(max(lo))),plafond_V33=min(amp(min(hi)),amp(min(clock)))/.75))
 save('ecarts',rows);save('sensibilite',sens)
 print('Écart maximal mV',max(q['ecart_max_mV'] for q in rows))
