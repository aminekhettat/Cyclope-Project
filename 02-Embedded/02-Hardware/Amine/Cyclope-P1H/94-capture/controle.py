"""Vérification analytique de la sensibilité de la marge haute au courant de pointe."""
import csv,sys,math,itertools
from pathlib import Path
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
def read(p):
 with open(p+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def key(x):return tuple(float(x[c]) for c in ('r','mode','profile','profil_paras','high'))
rails={key(x):float(x['marge_mV']) for x in read('../64-masses-nappe/mesures')}
points=[x for x in read('../65-interface-dvp/marges') if int(x['mode'])<2 and float(x['amplitude'])==.95]
valid=[x for x in points if rails[key(x)]>=0]
assert len(points)==96 and len(valid)==65
def mh(v,sel=valid):return min(float(x['MH_ESP_mV']) for x in sel)+750*(3.465-v)
def ml(v):return min(float(x['ML_ESP_mV']) for x in valid)+250*(v-3.094)
def response(c,tau,choice):
 # Temps en us, C en uF. Dérivée du courant constante sur chaque rampe.
 peak=(.400,.858)[choice//2]
 sign=2*(choice%2)-1
 rh=56e3*(1+.01*sign)
 rl=10e3*(1-.001*sign)
 ref=.5*(1+sign*.01)*(1+rh/rl)+sign*1e-7*rh
 R=30/c
 T=30+.015*c
 alpha=.015/(.015+R)
 def ramp(t):
  if t<=0:return 0
  a=math.exp(-t/tau)
  b=math.exp(-t/T)
  return alpha*(1-a)+(1-alpha)*(1-(T*b-tau*a)/(T-tau))
 def v(t):
  slope=(peak-.065)/5
  i=.065+slope*(min(5,max(0,t-10))-min(5,max(0,t-115)))
  return ref-.08*i-R*slope*tau*(ramp(t-10)-ramp(t-15)-ramp(t-115)+ramp(t-120))
 curve=[v(k/50) for k in range(12001)]
 return dict(minimum=min(curve[500:5751]),maximum=max(curve[5750:]),plateau=max(curve[1000:5751]),avant=max(curve[50:501]),recovery=curve[-1])
def idx(c,tau,q):return round(float(c)*1e6),round(float(tau)*1e6),int(q)
ref={idx(x['cap'],x['tau'],int(x['choice'])):x for x in read('../07-conversion/frontH07') if int(x['choice']) in (2,3)}
calc={i:response(*i) for i in itertools.product((12,24,36),(1,3,6,10),range(4))}
def compare(a,b):
 return max(abs(float(a[k])-float(b[k])) for k in ('minimum','maximum','recovery','plateau','avant') if k in b)
errors=[compare(calc[i],ref[i]) for i in calc if i[2]>=2]
assert len(errors)==24 and max(errors)<.001,max(errors)
print('Écart H07 en mV',max(errors)*1000)
pilot={idx(x['cap'],x['tau'],x['choix']):x for x in read('front400')}
assert set(pilot)=={i for i in calc if i[2]<2}
err=max(compare(calc[i],x) for i,x in pilot.items())
print('Écart 400 mA en mV',err*1000)
assert err<.001
if Path('frontH94.log').exists():
 lt={idx(x['cap'],x['tau'],x['choix']):x for x in lire('frontH94',48)}
 assert set(lt)==set(calc)
 diffs=[compare(calc[i],lt[i]) for i in calc]
 print('Écart H94 en mV',max(diffs)*1000)
 assert max(diffs)<.001
rows=[]
for c,tau,q in itertools.product((12,24,36),(1,3,6,10),(0,2)):
 a,b=calc[c,tau,q],calc[c,tau,q+1]
 v=max(b['maximum'],b['avant'],b['plateau'])
 rows.append(dict(mA=(400,858)[q//2],C_uF=c,tau_us=tau,Vmin=round(a['minimum'],6),Vmax=round(v,6),
  MH_avant_mV=round(mh(b['avant']),2),MH_plateau_mV=round(mh(b['plateau']),2),MH_mV=round(mh(v),2),
  ML_mV=round(ml(a['minimum']),2),MH_96_mV=round(mh(v,points),2),
  rail_OK=int(a['minimum']>=3 and v<=3.6),MH50_OK=int(a['minimum']>=3 and v<=3.6 and mh(v)>=50)))
save('sensibilite',rows)
for level in (400,858):
 g=[x for x in rows if x['mA']==level]
 print(level,'rail, haut positif, réserve 50 mV',sum(x['rail_OK'] for x in g),sum(x['MH_mV']>=0 for x in g),sum(x['MH50_OK'] for x in g))
# Translation exacte du modèle linéaire de H07 pour le seul remplacement de Rh.
# Vref ne change pas la réponse incrémentale de ce modèle à courant prescrit.
def setpoint(s,tol,drift):
 rh=56000*(1+s*tol)*(1+s*drift)
 rl=10000*(1-s*.001)*(1-s*drift)
 return .5*(1+s*.01)*(1+rh/rl)+s*1e-7*rh
scenarios=[]
for drift in (0,25e-6*45):
 for x in rows:
  i=(x['C_uF'],x['tau_us'],0 if x['mA']==400 else 2)
  low=calc[i]['minimum']+setpoint(-1,.001,drift)-setpoint(-1,.01,0)
  top=calc[i[0],i[1],i[2]+1]['maximum']+setpoint(1,.001,drift)-setpoint(1,.01,0)
  scenarios.append(dict(mA=x['mA'],C_uF=i[0],tau_us=i[1],derive_ppm=round(drift*1e6),
   Vmin=round(low,6),Vmax=round(top,6),MH_mV=round(mh(top),2),MH_96_mV=round(mh(top,points),2),
   rail_OK=int(low>=3 and top<=3.6),MH50_OK=int(low>=3 and top<=3.6 and mh(top)>=50)))
save('precision',scenarios)
for d,level in itertools.product((0,1125),(400,858)):
 g=[x for x in scenarios if x['mA']==level and x['derive_ppm']==d]
 print(d,level,'rail, haut positif, réserve 50 mV',sum(x['rail_OK'] for x in g),sum(x['MH_mV']>=0 for x in g),sum(x['MH50_OK'] for x in g))
