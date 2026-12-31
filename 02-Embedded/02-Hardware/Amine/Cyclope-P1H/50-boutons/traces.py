"""Lecture des vrais échantillons LTspice, sans extrapolation de la dernière fenêtre."""
import csv,sys,struct,hashlib,math,gzip
from pathlib import Path
def decode(path):
 raw=Path(path).read_bytes()
 if str(path).endswith('.gz'):raw=gzip.decompress(raw)
 p=raw.index('Binary:\n'.encode('utf-16le'))+16
 s=raw[:p].decode('utf-16le')
 names=[l.split()[1] for l in s.split('Variables:\n')[-1].splitlines() if len(l.split())>1]
 assert names==['time','V(en)','V(esp)','V(pg)','I(L1)','L1:flux']
 assert 'Flags: real forward' in s
 print(Path(path).name,hashlib.sha256(raw).hexdigest())
 group=[]
 trailing=(len(raw)-p)%28
 if trailing:
  assert Path(path).name in ("enableH50.raw","enableH50.raw.gz") and "stepped" in s
  print("Octets de la dernière mesure incomplète exclus",trailing)
  raw=raw[:-trailing]
 for t,en,v,pg,i,flux in struct.iter_unpack('<dfffff',raw[p:]):
  t=abs(t)*1e6
  if group and t<group[-1][0]:
   yield group
   group=[]
  assert all(map(math.isfinite,(t,en,v,pg,i)))
  group.append((t,en,v,pg,i))
 if group:yield group
def value(rows,time,col):
 for a,b in zip(rows,rows[1:]):
  if a[0]<=time<=b[0] and b[0]>a[0]:
   return a[col]+(time-a[0])/(b[0]-a[0])*(b[col]-a[col])
 raise ValueError(time)
def save(file,rows):
 with open(file,'w') as f:csv.writer(f,delimiter=';',lineterminator='\n').writerows(rows)
if len(sys.argv)==1:sys.argv.extend(['enableH50.raw.gz','finH50.raw.gz'])
data=list(decode(sys.argv[1]))
assert len(data)==8 and all(abs(x[-1][0]-550)<1e-5 for x in data[:7])
if len(sys.argv)>2:
 final=list(decode(sys.argv[2]))
 assert len(final)==1 and abs(final[0][-1][0]-550)<1e-5
 print('Différence à 300 µs, V',abs(value(final[0],300,2)-value(data[7],300,2)))
 data[7]=final[0]
rows=[['Essai','Vsource','Rsource_ohm','Impulsion_us','EN_max_V','V33_max_V','PG_max_V','IL_max_A','V33_509us_V','V33_549us_V','Fin_us','Points']]
compact=[['Essai','Temps_us','EN_V','V33_V','PG_V','IL_A']]
for n,g in enumerate(data):
 if g[-1][0]<549.999:continue
 r=[n,0 if not n else 1.8 if n>=6 else 3.3,100000 if n in [5,7] else 100,[1,2,10,100,500,500,500,500][n]]
 r+=[round(max(x[j] for x in g),8) for j in range(1,5)]
 r+=[round(value(g,t,2),8) for t in (509,549)]+[round(g[-1][0],5),len(g)]
 rows.append(r)
 print(*r)
 idx=0
 for t in range(551):
  while idx+1<len(g) and g[idx+1][0]<t:idx+=1
  if idx+1==len(g):idx-=1
  a,b=g[idx],g[idx+1]
  assert a[0]-1e-7<=t<=b[0]+1e-7
  compact.append([n,t]+[round(a[j]+(b[j]-a[j])*(t-a[0])/(b[0]-a[0]),8) for j in range(1,5)])
save('convertisseur.csv',rows)
save('chronologie.csv',compact)

assert len(rows)==9 and len(compact)==4409
for r in compact[1:]:
 if r[0]>=4 and r[1]==549:
  assert r[2]<.01 and r[3]>3.3 and r[4]>3.3
assert Path('finH50.cir').read_text()==Path('enableH50.cir').read_text().replace('.step param test 0 7 1','.param test=7')
for key,j in [('autor',4),('rail',5),('pgmax',6),('pic',7),('fin',9)]:
 line=next(l for l in Path('finH50.log').read_text().splitlines() if l.startswith(key+':'))
 assert abs(float(line.split('=')[1].split()[0])-rows[-1][j])<1e-5
