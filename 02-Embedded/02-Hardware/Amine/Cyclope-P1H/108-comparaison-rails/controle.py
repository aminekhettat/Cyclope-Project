"""Vérifier mesures et limites RC H108."""
import csv,math,re
from pathlib import Path
import bus as banc,perte
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
def values(name):
 s=Path(name+'H108.log').read_text()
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
v=values('perte')
for x in perte.cases():
 i=str(x['i']);t=v['coupure'+i]*1e6
 marge=x['R']*x['C']*math.log(3.3/(2.884-x['Vd']))-t
 pic=v['pic'+i]*1000
 assert (marge>0)==(abs(pic)<.001)
 assert abs(pic-4000*max(0,2.884-x['Vd']-v['tension'+i])/1554.5)<.001
 a.append(dict(**x,coupure_us=round(t,4),marge_us=round(marge,4),pic_mA=round(pic,5),Q_nC=round(v['charge'+i]*1e9,4)))
save('injection',a)
assert len(a)==72
for r in (1,6,33):
 for vd in (.15,.30):
  rows=[x for x in a if x['R']==r and x['Vd']==vd]
  print(r,vd,sum(x['pic_mA']==0 for x in rows),len(rows),max(x['pic_mA'] for x in rows))
import veille
v=values('veille')
a=[]
for x in veille.cases():
 i=str(x['i'])
 t=v['pwd'+i]*1e6-10
 assert abs(t-(x['delai_us'] if x['EN']=='RUN_N' else 0))<.03
 assert v['deb'+i]<.01
 assert (v['pic'+i]>2.8)==(x['cas']!='normal')
 assert (v['repli'+i]>2.8)==(x['cas']=='perte' and x['EN']=='RUN_N')
 assert (v['reveil'+i]<.2 and v['rst'+i]>2.8)==(x['cas']=='reprise')
 a.append(dict(**x,PWDN_us=round(t,4),**{k:round(v[k+i],5) for k in ('deb','pic','repli','reveil','rst')}))
save('demarrage',a)
print('Séquences',len(a),max(x['PWDN_us'] for x in a))
