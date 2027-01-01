"""Comparer le relâchement des lignes à un calcul RC en deux phases."""
from pathlib import Path
import math,csv,sys,struct
h,b=(Path(sys.argv[1])/'reposH90.raw').read_bytes().split('Binary:\n'.encode('utf-16le'),1)
cols=[l.split()[1][2:-1].lower() for l in h.decode('utf-16le').splitlines() if l.startswith('\t')][1:]
assert len(cols)==len(set(cols))==20
t,*data=zip(*struct.iter_unpack('<d20f',b))
t=[abs(x)*1e9 for x in t]
assert t[-1]>499999 and all(a<=b for a,b in zip(t,t[1:]))
d=dict(zip(cols,data))
with open('disparition.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('cas C_pF repos_ns fuite_uA tau_us V_liberee V_calculee erreur_mV max_diff_V premier_exces_us'.split())
 for s,cap,tq,leak,tau in zip('abcdefghjk',[30,30,30,60,60,30,30,30,8,8],[0,5,20,20,100,20,20,20,20,20],[0,0,0,0,0,1,5,1,1,5],[1,1,1,1,1,1,1,150,1,1]):
  j=next(i for i,u in enumerate(t) if u>=tq+.002)
  v=d['p'+s]
  expected=2.8*math.exp(-(tq+.0015)/(85*cap*.001))
  diff=[x-y for x,y in zip(v,d[s])]
  over=next((round(u/1000,5) for u,x in zip(t[j:],diff[j:]) if x>1),'')
  w.writerow([s,cap,tq,leak,tau,round(v[j],6),round(expected,6),round(abs(expected-v[j])*1000,4),round(max(diff[j:]),5),over])
assert 'Total elapsed time:' in Path('reposH90.log').read_text()
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
cases=lire('rappelH90',24)
assert 'Total elapsed time:' in Path('rappelH90.log').read_text()
with open('rappels.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('k pF R_kohm fuite_uA bas_V haut_V attente10_V lent_V final_V'.split())
 for k,x in enumerate(cases):
  assert int(x['k'])==k
  c=[8,30,60][k%3];r=[45,100,220,10000][k//3%4];leak=1 if k<12 else 5
  if r<=220:assert abs(x['final']-r*leak/1000)<.0001
  w.writerow([k,c,r,leak,*[round(x[i],6) for i in ('park','lost','late','normal','final')]])
with open('disparition.csv') as f:
 a=list(csv.DictReader(f,delimiter=';'))
 assert len(a)==10 and max(float(x['erreur_mV']) for x in a)<1
# Maximum analytique de deux exponentielles, temps en µs.
def max_delta(v0,fin,rc,tau,wait):
 v=(v0-fin)*math.exp(-wait/rc)
 candidates=[v0-2.8,fin+v-2.8,fin+v*math.exp(-(1000-wait)/rc)-2.8*math.exp(-(1000-wait)/tau)]
 if v>0 and rc>tau:
  t=math.log(2.8*rc/(v*tau))/(1/tau-1/rc)
  if 0<t<1000-wait:candidates.append(fin+v*math.exp(-t/rc)-2.8*math.exp(-t/tau))
 return max(candidates)
with open('ecarts.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('k profil theorie_V LTspice_V erreur_mV'.split())
 for k,x in enumerate(cases):
  r=[45,100,220,10000][k//3%4]
  if r>220:continue
  rc=r*[8,30,60][k%3]*.001
  for profile,vi,tau,wait in [('park',.1,1,0),('lost',2.8,1,0),('late',2.8,1,10),('normal',2.8,150,0)]:
   pred=max_delta(vi,r*(1 if k<12 else 5)/1000,rc,tau,wait)
   w.writerow([k,profile,round(pred,6),round(x[profile],6),round(abs(pred-x[profile])*1000,5)])
with open('ecarts.csv') as f:
 checks=list(csv.DictReader(f,delimiter=';'))
 assert len(checks)==72 and max(float(x['erreur_mV']) for x in checks)<4
 assert all((float(x['theorie_V'])>1)==(float(x['LTspice_V'])>1) for x in checks)
import re
with open('../85-ov3660/interface.csv',encoding='utf-8-sig') as f:
 mapping={x['Signal']:int(x['GPIO_cible']) for x in csv.DictReader(f,delimiter=';')}
assert [mapping[x] for x in 'D0 D1 D2 D3 D4 D5 D6 D7 PCLK HREF VSYNC'.split()]==[int(x) for x in re.findall(r'GPIO_NUM_(\d+)',Path('rappel_s3.cpp').read_text())]
