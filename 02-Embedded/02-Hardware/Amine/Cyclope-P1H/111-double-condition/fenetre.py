"""Pour chaque coin indépendant, seuils Schmitt exploratoires et temps depuis libération GPIO12."""
from itertools import product
from math import log
def cases():
 for v33,vio,rt,ct,vt,rpu,cpu,vp,rd,rl in product((3.094,3.465),(2.673,2.884),(4653,4747),(4.465,4.935),(1.2,2.32),(4653,4747),(15,60),(1.87,2.2),(1e12,45000,10000),(0,150)):
  # 2 µA de fuite cumulée des portes et 5 µA d'entrée CLK2, hypothèses de calcul.
  req=(vio/rpu-2e-6)/(1/rpu+1/rd)
  t12=-log(1-vp/req)*cpu*1e-6/(1/rpu+1/rd) if req>vp else None
  tau=(rt+rl)*ct*.001
  final=v33-.1-5e-6*(rt+rl)
  init=3.465*pow(2.718281828459045,-150/tau)+.1+5e-6*(rt+rl)
  tmin=tau*log((v33-init)/(v33-vt))
  tmax=-tau*log(1-vt/final)
  yield dict(rd=rd,req=req,t12=t12,charge_min=tmin,charge_max=tmax,init=init)
