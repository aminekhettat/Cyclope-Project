"""Relecture des bancs unitaires terminés, contrôle des mesures et des trois traces initiales."""
from pathlib import Path
import numpy as np,sys,csv,re
cache=Path(sys.argv[1])
cols='cas methode R_mOhm SYSmin ESPmin PGmin Imax Ieff Imoy us_sous315 us_max315 us_max300 VSYS_calc delta_mV P_contact_mW P_fil_mW'.split()
data=[]
def analyse(index,method,b):
 assert abs(b['t'][-1])>675e-6 and abs(b['t'][0])<570e-6
 t=abs(b['t'])*1e6
 assert np.all(np.diff(t)>=0)
 good=(t>=570)&(t<=675)
 x=t[good]
 v=b['v'][good].astype(float)
 vin=v[:,5];esp=v[:,1];pg=v[:,4];i=-v[:,7]
 def stats(limit):
  low=vin<limit
  dt=np.diff(x)
  spans=np.diff(np.r_[False,low,False].astype(int))
  lengths=x[np.where(spans==-1)[0]-1]-x[np.where(spans==1)[0]]
  return lengths.sum(),max(lengths,default=0)
 total,longest=stats(3.15)
 _,severe=stats(3.)
 r=(60,150,460)[index%3]+(30,50,70)[index//3]
 assert max(abs((3.32-vin)-i*r/1e3))<1e-4
 effective=np.sqrt(np.trapezoid(i*i,x)/(x[-1]-x[0]))
 avg=np.trapezoid(i,x)/(x[-1]-x[0])
 calc=(3.32+np.sqrt(3.32**2-4*r*.001*.858*3.3/.84))/2
 rec=[index,method,r,min(vin),min(esp),min(pg),max(i),effective,avg,total,longest,severe,calc,1000*(min(vin)-calc),effective**2*(10,20,20)[index//3],effective**2*(10,10,30)[index//3]]
 data.append([a if j<3 else round(float(a),6) for j,a in enumerate(rec)])
 return rec
def decode(path):
 buf=path.read_bytes()
 n=buf.index('Binary:\n'.encode('utf-16le'))+16
 head=buf[:n].decode('utf-16le')
 for idx,name in [(2,'V(esp)'),(5,'V(pg)'),(6,'V(vin)'),(8,'I(Vsys)')]:
  assert f'{idx}\t{name}\t' in head
 assert 'No. Variables: 10' in head
 return np.frombuffer(buf,dtype=[('t','<f8'),('v','<f4',(9,))],count=(len(buf)-n)//44,offset=n)
saved=np.load('initial.npz',allow_pickle=False)
b=np.zeros(len(saved['t']),dtype=[('t','<f8'),('v','<f4',(9,))])
b['t']=saved['t']
b['v'][:,[1,4,5,7]]=saved['v']
cuts=np.where(np.diff(abs(b['t']))<-.0001)[0]+1
assert len(cuts)==2
for j,part in enumerate(np.split(b,cuts)[:3]):analyse(j,'trap',part)
for stem,j in [('chemin',i) for i in [3,0,4,5,6,7,8]]+[('gear',i) for i in [5,6,7,8]]:
 name=f'{stem}{j}H36'
 log=Path(name+'.log')
 if not log.exists():continue
 s=log.read_text()
 assert 'Total elapsed time' in s and 'syntax error' not in s and 'failed' not in s
 method='gear' if j in [0,3] or stem=='gear' else 'trap'
 assert 'method='+method in s
 trace=decode(cache/(name+'.raw'))
 assert abs(trace['t'][-1])>=759.99e-6
 assert f'.param pathcase={j%3}' in Path(name+'.cir').read_text() and f'.param harness={j//3}' in Path(name+'.cir').read_text()
 v=analyse(j,method,trace)
 for k,n in enumerate(('vinbas','creux','pgmin','ipeak','irms','imoy'),3):
  target=float(re.search('^'+n+r': .*?=([-0-9.e+]+)',s,re.M)[1])
  assert abs(target-v[k])<.001,(n,target,v[k])
with open('chemins.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(cols);w.writerows(data)
print(len(data),'exécutions vérifiées,',len(set(x[0] for x in data)),'configurations sur neuf')
if '--final' in sys.argv:
 assert {x[0] for x in data}==set(range(9))
 assert {(0,'gear'),(0,'trap')}<=set((x[0],x[1]) for x in data)
 assert len({x[2] for x in data})==9
 assert all(x[4]>=3 for x in data)

