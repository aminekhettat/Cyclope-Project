"""Études de sensibilité. Modèles linéaires hypothétiques, sans validation de boucle active."""
from comparer import read,save,Path
import numpy as np
from itertools import product
rows=[];modes=[]
for v in ('H227','V1','V2'):
 p=Path('../233-boucles' if v=='H227' else 'test-reports/V1')
 mats=Path('../232-courant') if v=='H227' else p
 keys=['C7','C5','C6'];M=np.eye(3)*.5
 for r in read(p/'Mutuelles.csv'):
  if r['Boucle']=='Entree':
   a,b=keys.index(r['A']),keys.index(r['B'])
   M[a,b]+=float(r['M_nH'])
   if a!=b:M[b,a]=M[a,b]
 f=np.geomspace(.001,100,3001)
 s=2j*np.pi*f/1000
 for bias in [.25,.5,1]:
  c=np.array([1000 if v=='V2' else 100,10000,10000])*bias
  x=s[:,None,None]
  zcap=1/np.linalg.inv(M*x+np.eye(3)*(.02+1/(c*x))).sum(axis=(1,2))
  for fab in ['J','P']:
   def ohm(net):
    t=read(sorted(mats.glob(f'{fab}-{net}-*-Z.csv'))[0])
    return 1.1965*float(next(a['buck'] for a in t if a['Port']=='buck'))/1000
   r=ohm('VSYS')+ohm('GND')
   for L,extra in product([5,20,50],[0,1]):
    # Essai série 100 nH et DCR 50 mΩ. Source amont idéale.
    zsrc=r+.05*extra+s*(L+100*extra)
    Z=zcap*zsrc/(zcap+zsrc)
    H=zcap/(zcap+zsrc)
    band=f<=.1
    imax=np.argmax(abs(Z[band]))
    rows.append([v,fab,bias,r,L,extra,c.sum()/1000,f[imax],abs(Z[imax]),abs(Z[imax])*.6758185/3,max(abs(H)),*[20*np.log10(np.interp(q,f,abs(H))) for q in (2,24,48)],extra*.05*.6758185*1000,extra*.05*.5320234**2*1000])
save('Source','Carte Fab Fraction Cuivre_ohm Lsource_nH Filtre Cin_uF Fmax_BF_MHz Zmax_BF_ohm Ratio_BF Hmax H2_dB H24_dB H48_dB Chute_mV P_mW',rows)
# USB. Équivalent série par mode entre deux terminaisons résistives.
for freq,mode in product([6,12,24,48,100,240],['DM','CM']):
 for z in ([90] if mode=='DM' else [10,50,150]):
  for lf in ([5,20] if mode=='DM' else [100,500]):
   zs=.2+2j*np.pi*freq*lf/1000
   gain=2*z/(2*z+zs)
   modes.append([freq,mode,z,lf,20*np.log10(abs(gain)),np.angle(gain,deg=True),2.197*lf/(2*z+.2)])
save('Modes','MHz Mode Terminaison_ohm Lmodale_nH Gain_dB Phase_deg Front_10_90_ns',modes)
