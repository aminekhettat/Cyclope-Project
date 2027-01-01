"""Vérifier mesures et limites RC H107."""
import csv,math,re
from pathlib import Path
import banc
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
def values(name):
 s=Path(name+'H107.log').read_text()
 assert 'Total elapsed time:' in s and 'failed' not in s.lower()
 d={k:float(x) for k,x in re.findall(r'^(\w+): [^=\n]*?=\s*([-+.\deE]+)',s,re.M)}
 for k,t in re.findall(r'^(\w+): [^\n]+ AT ([-+.\deE]+)',s,re.M):d[k]=float(t)
 for k,t in re.findall(r"^(tr[0-9]+)=([-+.\deE]+)",s,re.M):d[k]=float(t)
 return d
a=[]
v=values('sccb')
for x in banc.bus():
 i=str(x['i']);r,c,_=banc.mux[x['m']]
 tr=v['tr'+i]*1e9
 assert abs(tr-math.log(7/3)*x['R']*(x['pF']+c)/1000)<1
 z=dict(esp=65,ack=150,faible=250)[x['sink']]
 low=v['bas'+i]
 assert abs(low-x['V']*(z+(r if z==65 else 0))/(x['R']+z+(r if z==65 else 0)))<.0001
 a.append(dict(**x,VOL=round(low,5),tr_ns=round(tr,3),VIH_ns=round(v['haut'+i]*1e9-100,3)))
save('sccb',a)
for m in banc.mux:
 for c in (75,120):
  rows=[x for x in a if x['m']==m and x['pF']==c]
  print(m,c,*[max(x[k] for x in rows) for k in ('tr_ns','VIH_ns')],*[max(x['VOL'] for x in rows if x['sink']==z) for z in ('esp','ack','faible')])
a=[]
v=values('iso')
for x in banc.perte():
 i=str(x['i']);r,c,t=banc.mux[x['m']]
 marge=x['R']*x['C']*math.log(3/2.584)-x['us']-t if t else None
 pic=v['pic'+i]*1000
 if t:assert (marge>0)==(abs(pic)<.001)
 a.append(dict(**x,marge_us=None if not t else round(marge,4),pic_mA=round(pic,5),Q_nC=round(v['charge'+i]*1e9,4),fin_mV=round(v['fin'+i]*1000,4)))
save('injection',a)
for x in a:
 if x['R']==1 and x['us']==20:print(x)
assert len(a)==27
import reset
v=values('reset')
a=[]
for x in reset.cases():
 i=str(x['i']);rst=v['rst'+i];ma=1000*(3.465-v['pin'+i])/x['R']
 r=dict(ouvert=1e9,masse=4.5,limite=1004.5)[x['mode']]
 assert abs(ma-3465/(r+x['R']))<.001 and abs(rst-2.884*r/(r+1485))<.0001
 a.append(dict(**x,RESETB_V=round(rst,5),contention_mA=round(ma,4)))
save('repos',a)
for x in a[: :9]:print(x)
