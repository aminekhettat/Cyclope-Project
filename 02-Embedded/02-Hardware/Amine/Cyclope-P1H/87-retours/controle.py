from pathlib import Path
import math,csv,sys,itertools
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
def read(p):
 with open(p+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
def key(x):return tuple(float(x[c]) for c in ('r','mode','profile','profil_paras','high'))
rails={key(x):float(x['marge_mV']) for x in read('../64-masses-nappe/mesures')}
points=read('../65-interface-dvp/marges')
buck=read('../07-conversion/extremesH07')
assert len(points)==576 and len(rails)==192 and len(buck)==3
vmin=min(float(x['creux']) for x in buck)
vmax=max(float(x['haut']) for x in buck)
rows=[]
for valid,f,reserve in itertools.product((0,1),(.90,.95,1.),(0,50,100)):
 g=[x for x in points if float(x['amplitude'])==f and int(x['mode'])<2 and (not valid or rails[key(x)]>=0)]
 assert len(g)==(65 if valid else 96)
 h=min(float(x['MH_ESP_mV']) for x in g)
 l=min(float(x['ML_ESP_mV']) for x in g)
 upper=min(3.6,3.465+(h-reserve)/750)
 lower=max(3.,3.094+(reserve-l)/250)
 # Necessary condition only. Apply identical translation to the entire converter waveform.
 lo=lower-vmin
 hi=upper-vmax
 rows.append(dict(rails_valides=valid,n=len(g),f=f,reserve_mV=reserve,MH_mV=h,ML_mV=l,
     V33_min=round(lower,5),V33_max=round(upper,5),decalage_min_mV=round(lo*1000,3),
     decalage_max_mV=round(hi*1000,3),largeur_mV=round((hi-lo)*1000,3)))
save('fenetre',rows)
def limit(vi,host,delay,vd):
 # Maximum excess above V33 + Vd after turn-off, for exponential rails.
 def excess(tau):
  t=delay
  if tau>host:
   t=max(t,(math.log(3.3*tau/(host*vi))-delay/tau)/(1/host-1/tau))
  return vi*math.exp(-(t-delay)/tau)-3.3*math.exp(-t/host)-vd
 a,b=0.,100000.
 if vi-3.3*math.exp(-delay/host)>=vd:return 0.
 for j in range(60):
  mid=(a+b)/2
  if excess(mid)>0:b=mid
  else:a=mid
 assert abs(excess(a))<1e-8
 return a
sweep=[]
for x,vd in itertools.product(read('dynamique'),(.2,.3,.4)):
 host=float(x['ohm'])*float(x['uF'])
 t=limit(float(x['VIO']),host,float(x['delai_us']),vd)
 sweep.append(dict(k=int(float(x['k'])),VD=vd,tau_max_us=round(t,4),I_decharge_min_mA_1uF=round(float(x['VIO'])*1000/t,2) if t else 'trop tard'))
 if vd==.3:assert (t<150)==(float(x['inhibit_mA'])>0)
save('decharge',sweep)
lt=lire('perteH87',36)
assert 'Total elapsed time:' in Path('perteH87.log').read_text()
compare=[]
for x,y in zip(read('dynamique'),lt):
 assert int(float(x['k']))==int(y['k'])
 row=dict(k=y['k'])
 for a,b,scale in [('low','t3_us',1e6),('clamp','seuil_us',1e6),('direct','direct_mV',1e3),('inhibit','inhibit_mV',1e3),('pair','pair_mV',1e3)]:
  row[b]=round(y[a]*scale,6)
  row['ecart_'+b]=round(abs(y[a]*scale-float(x[b])),6)
 compare.append(row)
save('verification',compare)
for col in compare[0]:
 if col.startswith('ecart'):
  print(col,max(x[col] for x in compare))
assert max(x['ecart_direct_mV'] for x in compare)<.6
assert max(max(x['ecart_seuil_us'],x['ecart_t3_us']) for x in compare)<.001
assert all(max(x['ecart_inhibit_mV'],x['ecart_pair_mV'])<.001 for x in compare)
front=lire('frontH87',10)
assert {int(x['k']) for x in front}=={int(x['k']) for x in compare if x['ecart_direct_mV']>.001}
fine=read('dynamique')
replay=[]
for x in front:
 k=int(x['k'])
 pred=float(fine[k]['direct_mV'])
 replay.append(dict(k=k,independant_mV=pred,lt_mV=round(x['direct']*1000,6),ecart_mV=round(abs(pred-x['direct']*1000),6)))
save('front',replay)
assert max(x['ecart_mV'] for x in replay)<.005
for bench in ('frontH87','perteH87'):
 log=Path(bench+'.log').read_text().lower()
 assert 'total elapsed time:' in log and not any(x in log for x in ('warning:', 'failed', 'error:'))
