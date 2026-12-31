"""Étude de sensibilité, extrêmes simultanés et retour à 1 mA."""
from modele import *
def sweep():
 for r,ind,cap in product(ranges[0],(.005,.025),(.1,.47,1.,2.2)):
  runs=[network(r,m,p,0,0,cap,ind,t) for m,p,t in product((0,1),range(3),(.05,.1,.5))]
  vv=np.array([2.716,2.716,1.47276])
  fall=vv-np.min([[x[k+'min'] for k in 'iad'] for x in runs],0)
  rise=np.max([[x[k+'max'] for k in 'iad'] for x in runs],0)-vv
  # Superposition exacte avec sources de tension constantes et charges imposées.
  for arch,io,err,dd in [('H60',2.8,.03,.02724),('H63',2.8,.03,.045),('ALDO_290',2.9,.03,.02724),('IO_precis',2.8,.015,.02724)]:
   lo=np.array([io*(1-err),2.716,1.5-dd])-fall-np.array([2.7,2.6,1.425])
   hi=np.array([3,3,1.575])-np.array([io*(1+err),2.884,1.5+dd])-rise
   a=dict(variante=arch,R_mohm=r*1000,L_nH=ind*1000,C_uF=cap)
   a.update({k:v*1000 for k,v in zip(['IO_bas','A_bas','D_bas','IO_haut','A_haut','D_haut'],[*lo,*hi])})
   a.update(IO_cible_min_V=(2.7+fall[0])/(1-err),IO_cible_max_V=(3-rise[0])/(1+err),marge_mV=min(min(lo),min(hi))*1000)
   yield a
if __name__=='__main__':
 rows=list(sweep())
 save('sensibilite',rows)
 for arch in ['H60','H63','ALDO_290','IO_precis']:
  a=[x for x in rows if x['variante']==arch]
  print(arch,sum(x['marge_mV']>=0 for x in a),len(a))
  for x in a:
   if x['R_mohm']==75 and x['C_uF'] in (.1,1.) and x['L_nH']==25:
    print(x['C_uF'],*[round(x[k],3) for k in ('IO_bas','D_bas','IO_haut','D_haut','marge_mV')])
