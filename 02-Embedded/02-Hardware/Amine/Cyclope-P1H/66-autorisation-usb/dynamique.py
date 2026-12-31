"""Contrôle indépendant en conduction. Source de Thévenin avec plafond de courant."""
from controle import *
from math import expm1
VTRIP=1.223*(1+34800*1.001/(10000*.999))+.1e-6*34800*1.001
def simulate(r,imax,dt,early=False):
 peak,edge,rc,c,delay=[float(r[k]) for k in ('vpeak','edge','cable','co','delay')]
 ron,esr,rl=.0282,.02,50
 rd=rc+ron
 cap=5*rl/(rl+rd)
 # Équivalent RC vu par le condensateur. Avec la limitation, Vth=Imax*RL et Rth=RL.
 rp=rd*rl/(rd+rl)
 frac=rl/(rd+rl)
 rate=-expm1(-dt/((rp+esr)*c))
 limited=-expm1(-dt/((rl+esr)*c))
 tm=edge*(VTRIP-5)/(peak-5)
 ov=tm if early else None
 fast=None
 vout=cap
 t=0
 maxout=maxa=0
 while t<edge+100e-6:
  vs=5+(peak-5)*min(1,t/edge)
  vt=vs*frac
  vout=cap+(vt-cap)*esr/(rp+esr)
  amp=(vs-vout)/rd
  if amp>imax:
   amp=imax
   vt=amp*rl
   vout=cap+(vt-cap)*esr/(rl+esr)
   cap+=(vt-cap)*limited
  else:cap+=(vt-cap)*rate
  bus=vout+amp*ron
  maxout=max(maxout,vout)
  maxa=max(maxa,amp)
  if ov is None and bus>=VTRIP:ov=t
  # Stress favorable. Seuil pris à 3 fois le nominal historique R3, sans tolérance.
  if not early and fast is None and amp>3*3334/2550:fast=t
  if (ov is not None and t>=ov+delay) or (fast is not None and t>=fast+.5e-6):break
  t+=dt
 else:raise ValueError(r)
 return maxout,maxa,t
if __name__=='__main__':
 rows=[]
 for j,r in enumerate(read('surtension',72)):
  err=abs(simulate(r,1e6,1e-9,True)[0]-r['peak'])
  for limit in [1.5,3,1e6]:
   v,i,t=simulate(r,limit,2e-9)
   v2,i2,t2=simulate(r,limit,1e-9)
   rows.append(dict(cas=j+1,source_A=limit if limit<1e6 else 'sans plafond',pic_V=round(v2,6),courant_A=round(i2,5),
    ouverture_us=round(t2*1e6,4),variation_pas_mV=round(abs(v-v2)*1000,4),ecart_modele_LT_mV=round(err*1000,4)))
 save('dynamique',rows)
 for lim in [1.5,3,'sans plafond']:
  a=[r for r in rows if r['source_A']==lim]
  print(lim,len(a),sum(x['pic_V']>5.5 for x in a),*[max(r[k] for r in a) for k in ('pic_V','variation_pas_mV','ecart_modele_LT_mV')])
