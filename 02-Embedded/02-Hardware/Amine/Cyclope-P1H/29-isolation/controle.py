from pathlib import Path
import numpy as np
import csv,sys,re
base=Path(sys.argv[1])
def get(name,count):
 s=Path(name+'.log').read_text()
 assert 'Total elapsed time' in s and not re.search('error:|current not found|failed|singular matrix',s,re.I)
 rows=[dict((a,float(b)) for a,b in (x.split('=') for x in l.split())) for l in re.findall(r'^\.step (.*)',s,re.M)]
 assert len(rows)==len(set(map(str,rows)))==count
 for m in s.split('Measurement: ')[1:]:
  k,_,*v=m.splitlines()
  for i,r in enumerate(rows):
   j,x,*_=v[i].split()
   assert int(j)==i+1
   if x=='failed':
    assert (name=='drainH16' and k=='tr') or (name=='sccbH16' and k in ('trclk','sample','highclk'))
    r[k]=float('inf')
   else:r[k]=float(x)
 return rows
def raw(name):
 b=(base/(name+'.raw')).read_bytes()
 off=b.index('Binary:\n'.encode('utf-16le'))+16
 names=[l.split()[1][2:-1] for l in b[:off].decode('utf-16le').split('Variables:\n')[1].splitlines() if l.startswith('\t')][1:]
 ar=np.frombuffer(b,offset=off,dtype=[('t','<f8'),('v','<f4',(len(names),))])
 for a in np.split(ar,np.where(np.diff(np.abs(ar['t']))<0)[0]+1):
  yield abs(a['t'])*1e9,dict(zip(names,a['v'].T))
def save(name,rows):
 with open(name+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
loss=get('perteH29',72)
save('perteH29',loss)
for i in range(6):
 g=[r for r in loss if r['trial']==i and r['pull']==2200 and r['bleed']==100000]
 print('cas',i,'V à 4,8 puis 8,99 ms et max source caméra mA',[(round(r['espback'],4),round(r['off'],4),round(r['lost']*1e3,3)) for r in g])
rows=[]
for r,(t,x) in zip(get('dvpH29',36),raw('dvpH29'),strict=True):
 x={k[2:]:v for k,v in x.items()}
 assert len(x)==11
 per=1e9/r['freq']
 clk=x['pclk']
 for esp in (3.3,):
  vh,vl=.75*esp,.25*esp
  def rising(z):
   return t[np.where((clk[1:]>=z)&(clk[:-1]<z))[0]+1]
  def edge(z,i):
   a=rising(z)
   c=10+per*(.5+i)
   return a[(a>=c)&(a<c+per*.5)]
  ok=all(len(edge(z,i))==1 for i in (0,1) for z in (vl,vh))
  for k,v in x.items():
   level=[];setup=[];hold=[]
   for i in (0,1):
    center=10+per*(.5+i)
    if k=='pclk':
     center+=.25*per
     high=True
    else:high=i==0
    level.append(float(np.interp(center,t,v)))
    if k=='pclk':level.append(float(np.interp(center+.5*per,t,v)))
    if ok and k!='pclk':
     q=v>=vh if high else v<=vl
     first=edge(vl,i)[0];last=edge(vh,i)[0]
     before=t[(t<first)&~q];after=t[(t>last)&~q]
     if np.all(q[(t>=first)&(t<=last)]) and len(before) and len(after):
      setup.append(first-before[-1]-0.08);hold.append(after[0]-last-0.08)
     else:setup.append(-1);hold.append(-1)
   rows.append(dict(**r,esp=esp,signal=k,mh=min(level[::2])-vh,ml=vl-max(level[1::2]),clock=int(ok),setup_ns=min(setup,default=''),hold_ns=min(hold,default=''),peak=max(v),low=min(v)))
save('dvpH29',rows)
for f in (12,24,48,54):
 for c in range(3):
  g=[r for r in rows if r['freq']==f*1e6 and r['corner']==c and r['signal']!='pclk']
  assert len(g)==30
  valid=[r for r in g if r['clock'] and min(r['setup_ns'],r['hold_ns'])>0]
  print(f,c,'valides',len(valid),'sur 30, minima ns, échecs avec 3/6/10 ns',*[round(min((r[k] for r in valid),default=-1),2) for k in ('setup_ns','hold_ns')],*[30-sum(min(r['setup_ns'],r['hold_ns'])>sk for r in valid) for sk in (3,6,10)])
long=get('longH29',72)
save('longH29',long)
for bleed in [150,100000]:
 for pull in [1500,2200]:
  for leakage in [0,2.5e-6]:
   g=[r for r in long if r['bleed']==bleed and r['pull']==pull and r['leakage']==leakage]
   assert len(g)==6
   print('205 ms',bleed,pull,leakage,*[round(r['late'],4) for r in sorted(g,key=lambda r:r['trial'])])
common=get('communH29',108)
save('communH29',common)
for r in common:r['cstore']=round(r['cstore']*1e6,2)
for bleed in [150,100000]:
 for cap in [2.2,10,47]:
  for sink in [0,.002,.03]:
   g=[r for r in common if r['bleed']==bleed and r['cstore']==cap and r['sink']==sink]
   assert len(g)==6
   print('Vmax après 6,01 ms',bleed,cap,sink,*[round(r['vmax'],4) for r in sorted(g,key=lambda r:r['trial'])])
pic=get('picH29',108)
save('picH29',pic)
for c in [2.2,10,47]:
 for i in [0,1,2,3,4,5]:
  g=[r for r in pic if round(r['cstore']*1e6,2)==c and r['trial']==i]
  assert len(g)==6
  print('µF, cas, pic mA et charge µC max',c,i,round(max(r['peak'] for r in g)*1e3,3),round(max(r['charge'] for r in g)*1e6,4))
for r,q in zip(common,pic,strict=True):
 assert (r['trial'],r['bleed'],r['cstore'],r['sink'])==(q['trial'],q['bleed'],round(q['cstore']*1e6,2),q['sink'])
 assert abs(r['vmax']-q['vmax'])<.001
assert all(q['peak']>=0 and q['charge']>=-1e-14 for q in pic)
