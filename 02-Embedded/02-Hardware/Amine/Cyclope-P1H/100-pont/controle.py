"""Recalcul par lois des nœuds, puis recherche des bornes d'amplitude à la réception."""
from pont import *
import re
def save(file,rows):
 with open(file+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
log=Path('pontH100.log').read_text()
assert 'Total elapsed time' in log and 'failed' not in log.lower()
sim={k:float(v) for k,v in re.findall(r'^(\w+): [^=\n]*?=([-+.\deE]+)',log,re.M)}
assert len(sim)==48
def key(x):return tuple(float(x[k]) for k in ('r','mode','profile','profil_paras','high'))
valid={key(x) for x in read('64-masses-nappe/mesures') if int(x['mode'])<2 and float(x['marge_mV'])>=0}
points=read('65-interface-dvp/marges')
def high(f):return {key(x):float(x['MH_ESP_mV']) for x in points if key(x) in valid and float(x['amplitude'])==f}
h95,h100=high(.95),high(1)
assert len(h95)==len(h100)==len(valid)==65
rows=[];errors=[]
for k,(name,side,a,b,v,ib) in enumerate(corners()):
 dc=v*(1+a/b)+a*ib
 errors.append(abs(dc-sim['cons'+str(k)]))
 for j,(ma,test,w,ref) in enumerate(sources()):
  fn,tag=(min,'min') if side<0 else (max,'max')
  i,raw=fn(enumerate(float(x['V(esp)_'+tag]) for x in w),key=lambda p:p[1])
  value=sim[f'ext{j}{k}']
  errors.append(abs(value-(raw+dc-ref)))
  rows.append(dict(pont=name,coin=side,mA=ma,test=test,t_us=i+530,brut=raw,consigne_origine=round(ref,6),consigne=round(dc,6),V33=round(value,6)))
save('rejeu',rows)
assert max(errors)<1e-6,max(errors)
print('Écart maximal µV',max(errors)*1e6)
out=[]
for name in dict.fromkeys(x['pont'] for x in rows):
 for current in (400,858,0):
  a=[x for x in rows if x['pont']==name and (not current or x['mA']==current)]
  lo=min(x['V33'] for x in a);hi=max(x['V33'] for x in a)
  mh={k:h95[k]+750*(3.465-hi) for k in valid}
  ratio=max(.95+.05*(50-mh[k])/(h100[k]-h95[k]) for k in valid)
  out.append(dict(pont=name,mA=current or 'tous',Vmin=lo,Vmax=hi,marge_3V_mV=round(1000*(lo-3),3),
   MH95_mV=round(min(mh.values()),3),positifs=sum(m>=0 for m in mh.values()),reserve50=sum(m>=50 for m in mh.values()),
   VOH50_pct=round(100*ratio,4),latitude_mV=round(1000*(lo-3)+(min(mh.values())-50)/.75,3)))
save('bilan',out)
assert all(x['latitude_mV']<0 for x in out if x['mA']=='tous')
