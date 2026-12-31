from pathlib import Path
import numpy as np
import csv,sys,re
base=Path(sys.argv[1])
def get(name,count):
 s=Path(name+'.log').read_text()
 assert 'Total elapsed time' in s and 'Error:' not in s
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
for name,n in [('drainH16',192),('horsH16',64),('retourH16',16),('glitchH16',36),('isoH16',8),('isoAH16',8)]:
 a=get(name,n)
 if name=='drainH16':
  for r in a:
   r['SCCB_RC']=int(max(r['tr'],r['tf'])<=300e-9)
   r['marge_ESP']=min(r['sdahigh'],r['sclhigh'])-.75*3.465
   r['pwd70']=r['pwdhigh']-.7*2.716
  for p in (2200,3300,4700,10000):
   g=[r for r in a if not r['weak'] and r['pull']==p]
   print('OD',p,'tr ns',*[round(r['tr']*1e9,1) for r in g if r['pad']==10000],'SDA marge min',min(r['marge_ESP'] for r in g),'PWD min',min(r['pwdhigh'] for r in g))
 save(name,a)
for model in ['mclkH16','mclkAH16']:
 a=get(model,45)
 for r,(t,x) in zip(a,raw(model),strict=True):
  v=x['rx']/r['supply']
  def cross(z):
   k=np.where((v[1:]>z)!=(v[:-1]>z))[0]
   return t[k]+(z-v[k])*(t[k+1]-t[k])/(v[k+1]-v[k])
  for k,l in [('r',62.16667),('f',83)]:
   def points(z):
    c=cross(z)
    return c[(c>=l)&(c<l+20)]
   lo,hi=(.1,.9) if k=='r' else (.9,.1)
   r[k+'_ns']=points(hi)[0]-points(lo)[0]
   r[k+'_n50']=len(points(.5))
  r['over']=r['hi']-r['supply']
 save(model,a)
 for rs in (.1,22,33,47,68):
  g=[r for r in a if r['rs']==rs]
  print(model,rs,'tr tf ns, over V, lo V, n50',*[round(max(r[k] for r in g),3) for k in ('r_ns','f_ns','over')],round(min(r['lo'] for r in g),3),max(max(r['r_n50'],r['f_n50']) for r in g))
rows=[]
for r,(t,x) in zip(get('dvpH16',36),raw('dvpH16'),strict=True):
 assert len(x)==11
 per=1e9/r['freq']
 clk=x['pclk']
 for esp in (3.135,3.3,3.465):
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
save('dvpH16',rows)
for s in (1,.95,.9):
 for esp in (3.3,3.465):
  g=[r for r in rows if r['esp']==esp and r['scale']==s]
  print('DVP',s,esp,'min mh ml, clock invalid, sample invalid',round(min(r['mh'] for r in g),4),round(min(r['ml'] for r in g),4),sum(not r['clock'] for r in g if r['signal']=='pclk'),sum(r['setup_ns']==-1 for r in g))
a=get('sccbH16',100)
for r in a:
 r['valid']=int(max(r['trclk'],r['trdata'],r['tfclk'])<=300e-9 and 600e-9<=r['highclk']<1e-4 and r['lowclk']>=1.3e-6 and r['sample']<1e-4 and r['sample']>=r['ready'] and r['lowdata']<=.25*3.135)
save('sccbH16',a)
for p in (1000,1500,2200,3300,4700):
 g=[r for r in a if r['pull']==p]
 print('SCCB',p,'cap pF pass tous cas',*[c for c in (15,35,50,75,120) if all(r['valid'] for r in g if round(r['cap']*1e12)==c)])
for corner in range(3):
 a=[{k:float(v) for k,v in x.items()} for x in csv.DictReader(open('mclkAH16.csv'),delimiter=';')]
 print('MCLK V1 coin',corner,'max ns par Rs',*[round(max(max(r['r_ns'],r['f_ns']) for r in a if r['corner']==corner and r['rs']==rs),2) for rs in (.1,22,33,47,68)])
for f in (12,24,48,54):
 g=[r for r in rows if r['esp']==3.3 and r['scale']==1 and r['corner']==0 and r['freq']==f*1e6 and r['signal']!='pclk']
 print('PCLK MHz',f,'fenêtre nominale ns',*[round(min(r[k] for r in g),2) for k in ('setup_ns','hold_ns')])
# Courbes réelles calculées, deux périodes de 48 MHz sur les trois lignes PCLK
fig=['<svg xmlns="http://www.w3.org/2000/svg" width="930" height="630" viewBox="0 0 930 630"><rect width="100%" height="100%" fill="white"/><g fill="#183050" font-family="sans-serif" font-size="15">']
fig.append('<text x="30" y="28" font-size="19">PCLK 48 MHz · Sortie pleine échelle supposée · ESP 3,3 V</text>')
for r,(t,x) in zip(get('dvpH16',36),raw('dvpH16'),strict=True):
 if r['scale']!=1 or r['freq']!=48e6:continue
 c=int(r['corner']);y=166+191*c
 title=['21 mm · 10 pF · 35 Ω','78 mm · 25 pF · 65 Ω','21 mm · 8 pF · 20 Ω'][c]
 fig.append(f'<text x="30" y="{y-106}">{title}</text>')
 for val in (0,.825,2.475):
  fig.append(f'<path d="M92 {y-23*val}h800" stroke="#ae5555" stroke-dasharray="4 4"/><text x="20" y="{y-23*val+4}">{val} V</text>')
 for tm in range(10,61,10):
  fig.append(f'<text x="{80+16*(tm-10)}" y="{y+47}">{tm} ns</text>')
 pts=' '.join(f'{92+16*(a-10):.2f},{y-23*b:.3f}' for a,b in zip(t,x['pclk']) if 10<=a<=60)
 fig.append(f'<polyline points="{pts}" fill="none" stroke="#12679a" stroke-width="2"/>')
Path('pclk.svg').write_text('\n'.join(fig+['</g></svg>\n']))
