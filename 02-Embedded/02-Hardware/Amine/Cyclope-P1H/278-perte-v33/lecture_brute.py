"""Lecture de la partie close de la trace H278, signaux utiles seulement."""
from limites import *
import struct,sys,re,hashlib,gzip,numpy as np
if len(sys.argv)>1:
 p=Path(sys.argv[1])
 assert p.name=='Perte.raw' and p.with_suffix('.cir').read_bytes()==Path('Perte.cir').read_bytes()
 b=p.read_bytes()
else:
 a,=read('Perte-archive')
 assert a['SHA256_CIR']==hashlib.sha256(Path('Perte.cir').read_bytes()).hexdigest()
 b=gzip.decompress((Path.home()/'.cache/cyclope-validation/H278'/('Perte-'+a['SHA256_RAW']+'.raw.gz')).read_bytes())
 assert hashlib.sha256(b).hexdigest()==a['SHA256_RAW']
pos=b.index('Binary:\n'.encode('utf-16le'))+16
h=b[:pos].decode('utf-16le')
assert 'Flags: real double forward' in h
n=int(re.search(r'No. Variables:\s*(\d+)',h)[1])
q=int(re.search(r'No. Points:\s*(\d+)',h)[1])
idx={k.lower():int(i) for i,k in re.findall(r'\t(\d+)\t([^\t]+)\t(?:voltage|device_current)',h)}
assert n==511
q=min(q,(len(b)-pos)//(n*8))
y=np.frombuffer(b,dtype='<f8',count=n*q,offset=pos).reshape(q,n)
t=abs(y[:,0])*1.e6
assert np.all(np.diff(t)>0)
print(q,t[-1])
if t[-1]<1005:sys.exit()
rows=[];events=[]
for j in range(24):
 def trace(k):return y[:,idx[k]]
 vo=trace('v(o%d)'%j);vi=trace('v(i%d)'%j);vr=trace('v(m%d)'%j);i=trace('i(vsrc%d)'%j)
 mask=t>=1000
 v=vo-vi
 rows.append([j,t[-1],float(np.interp(990,t,vr)),max(v[mask]),max(i[mask]),t[mask][np.argmax(v[mask])],min(vr[mask]),vr[-1]])
 if j>=18:
  z=np.flatnonzero(mask&(v>.3))[0]
  assert t[z-1]>1000 and v[z-1]<=.3
  p=np.argmax(i)
  a=np.flatnonzero(t>=1000)[0]
  ic=-trace('i(ci%d)'%j)
  time=np.interp(.3,v[z-1:z+1],t[z-1:z+1])
  low=np.flatnonzero(mask&(vi<1.45))[0]
  assert low<z
  tv=np.interp(1.45,vi[low-1:low+1][::-1],t[low-1:low+1][::-1])
  events.append([j,t[z-1]-1000,t[z]-1000,time-1000,vo[z-1],vi[z-1],i[z-1],ic[z-1],t[p]-1000,i[p],ic[p],i[p]-ic[p],v[p],max(i[a:z]),tv-1000,max(i[a:low]),max(ic[a:low])])
assert len(events)==6
save('Passage','Cas Avant_us Apres_us Limite_us SortieAvant_V EntreeAvant_V RetourAvant_A C155Avant_A Tpic_us Pic_A C155pic_A AutresPic_A EcartPic_V MaxAvant_A T145_us PicAvant145_A C155Avant145_A',events)

for r in rows[::3]:print(r[:5])
save('Brut','Cas Fin_us DVavant_V EcartMax_V RetourPic_A InstantMax_us DVmin_V DVfin_V',rows)
