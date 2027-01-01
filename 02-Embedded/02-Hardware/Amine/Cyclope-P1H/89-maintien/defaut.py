"""Contrôle du scénario de perte d’alimentation externe du capteur."""
from pathlib import Path
import struct,csv,sys,math
h,b=(Path(sys.argv[1])/'defautH89.raw').read_bytes().split('Binary:\n'.encode('utf-16le'),1)
cols=[l.split()[1][2:-1].lower() for l in h.decode('utf-16le').splitlines() if l.startswith('\t')][1:]
assert len(cols)==20
t,*data=zip(*struct.iter_unpack('<d20f',b))
t=[abs(x)*1e6 for x in t]
assert t[-1]>=999.99
d=dict(zip(cols,data))
with open('defaut.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('cas clamp voies ohm Rmaintien_k liberation_us Vio_final Vpad_final max_pad_moins_io_V premier_exces_us pic_total_mA final_mA'.split())
 for s in 'abcdefghjk':
  n=1 if s=='d' else 11
  rail,pad=d[s],d['p'+s]
  load=1 if s in 'fk' else 1000 if s=='g' else 150
  clamp=s not in 'ahjk'
  dif=[v-r for v,r in zip(pad,rail)]
  peak=max(0,max(dif)-.3)*20*n*clamp
  end=max(0,dif[-1]-.3)*20*n*clamp
  if not clamp:assert abs(rail[-1]-2.8*math.exp(-1000/load))<1e-5
  w.writerow([s,int(clamp),n,load,100 if s=='c' else 12,0 if s in 'jk' else 50 if s in 'eh' else 'maintenu',*[round(x,6) for x in (rail[-1],pad[-1],max(dif))],next((round(u,3) for u,x in zip(t,dif) if x>1),''),round(peak,5),round(end,5)])
