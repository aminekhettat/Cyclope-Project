"""Transfert conditionnel du connecteur vers le module à tension J2 imposée."""
from reseau import *
from scipy.optimize import minimize_scalar
rows=[]
for flex,leg,cm,esl in itertools.product((10,20),(5,25),(100,1000),(.25,.5,1.)):
 def gain(f):
  s=2j*np.pi*f*.001
  cap=.02+s*esl+1/(cm*s)
  return abs(cap/(cap+2*(flex*.001*1.17685+s*leg)))
 f0=1e3/(2*np.pi*np.sqrt(cm*(2*leg+esl)))
 m=minimize_scalar(lambda f:-gain(f),bounds=(.05,2*f0),method='bounded',options={'xatol':1e-10})
 grid=np.geomspace(.05,300,150001)
 assert m.success and abs(-m.fun-max(gain(grid)))<1e-5
 rows.append([flex,leg,cm,esl,f0,m.x,-m.fun,gain(20),gain(24),gain(240)])
save('Resonance','Flex_mOhm L_branche_nH Module_nF ESL_module_nH LC_MHz Pic_MHz Gain_pic Gain_20 Gain_24 Gain_240',rows)
print('Resonance',min(r[5] for r in rows),max(r[5] for r in rows),min(r[6] for r in rows),max(r[6] for r in rows))
p=read('Spectre')
assert len(p)==1152
match={}
for r in p:
 key=tuple(list(r.values())[1:9])
 match.setdefault(key,{})[r['Carte']]=r
assert len(match)==384
out=[]
for variant in ('V1','V2'):
 for field in ('J2_charge_mV','Module_mV','U161_mV'):
  d=[float(v[variant][field])-float(v['H227'][field]) for v in match.values()]
  out.append([variant,field,len(d),min(d),max(d)])
print(out)
save('Paires','Carte Port Cas Delta_min_mV Delta_max_mV',out)
