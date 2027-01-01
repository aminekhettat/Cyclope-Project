from modele import *
from capacites import capacitance
import re
def calc(m,r,state,t,C=None):
 # États en V et A, temps en ns. Réponse exacte à une rampe de durée 4 ns.
 g=np.linalg.inv(m)
 a=np.block([[np.zeros_like(g),np.diag(1000/cap) if C is None else 1000*np.linalg.inv(C)],[-g,-r*g]])
 b=np.r_[2.52*pattern(state)/4,np.zeros(11)]
 vals,vec=np.linalg.eig(a)
 assert max(vals.real)<0
 c=np.linalg.solve(vec,b)
 def ramp(dt):
  x=np.maximum(dt,0)
  return b[:11,None]*x-((vec[:11]*(c/vals))@np.expm1(vals[:,None]*x)).real
 return (1.4-1.26*pattern(state))[:,None]+ramp(t-8)-ramp(t-12)
def result(mode,r,state,length=21,radius=.05,height=.1,extra=1,tem=False):
 m=matrix(mode,length,radius,height,extra)
 t=np.arange(0,40,.01)
 # Ajuster la capacité de ligne en même temps que sa longueur.
 global_snapshot=cap.copy()
 cap[:]+=(length-21)*6/55
 try:v=calc(m,r,state,t,capacitance(mode,length,radius,height) if tem else None)
 finally:cap[:]=global_snapshot
 p=v[names.index('pclk')]
 low=np.flatnonzero(p<=.56)
 mutual=m[np.triu_indices(11,1)]
 return dict(mode=mode,R=r,motif=state,mm=length,rayon_mm=radius,h_mm=height,ajout_nH=extra,
  Mmin=mutual.min(),Mmax=mutual.max(),Vmin=v.min(),Vmax=v.max(),
  Pmin=p.min(),rebond=p[low[0]:].max() if len(low) else '',fin_mV=1000*abs(v[:,-1]-1.4-1.26*pattern(state)).max())
if __name__=='__main__':
 sweep=[]
 for mode in ('fil','plan'):
  for r,state,length,radius,height,extra in itertools.product((35,65),('tous','vsync'),(13,21),(.04,.06),((.08,.15) if mode=='plan' else (.1,)),(.2,1,2)):
   sweep.append(result(mode,r,state,length,radius,height,extra))
 save('sensibilite',sweep)
 rows=[result(m,r,s) for m,s,r in cases()]
 save('nominal',rows)
 for mode in ('fil','plan'):
  for r in (35,65):
   a=[q for q in sweep if q['mode']==mode and q['R']==r]
   print(mode,r,len(a),sum(q['Vmin']<0 for q in a),sum(q['Vmin']<-.5 for q in a),sum(q['rebond']>=1.08 for q in a),round(min(q['Vmin'] for q in a),4))
 coupled=[result(q['mode'],q['R'],q['motif'],q['mm'],q['rayon_mm'],q['h_mm'],q['ajout_nH'],True) for q in sweep]
 save('sensibilite_tem',coupled)
 for mode in ('fil','plan'):
  for r in (35,65):
   a=[q for q in coupled if q['mode']==mode and q['R']==r]
   print('TEM',mode,r,len(a),sum(q['Vmin']<0 for q in a),sum(q['Vmin']<-.5 for q in a),sum(q['rebond']>=1.08 for q in a),round(min(q['Vmin'] for q in a),4))
