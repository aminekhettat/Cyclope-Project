"""Relever le passage réel de la tension locale sous 100 mV, dans le modèle uniquement."""
from pathlib import Path
import numpy as np,csv,sys
def series(n):
 f=Path(sys.argv[1])/(n+'102.raw')
 with open(f,'rb') as file:h=file.read(4096).split('Binary:\n'.encode('utf-16-le'))[0]
 assert '2\tV(local)' in h.decode('utf-16-le') and '6\tV(q)' in h.decode('utf-16-le')
 raw=np.memmap(f,mode='r',offset=len(h)+16,dtype=[('t','<f8'),('v','<f4',(8,))])
 t=abs(raw['t'])
 limites=np.r_[0,np.flatnonzero(np.diff(t)<0)+1,len(t)]
 rows=list(csv.DictReader(open(n+'102.csv'),delimiter=';'))
 assert len(limites)==len(rows)+1
 for i,r in enumerate(rows):
  j=slice(*limites[i:i+2]);x=t[j];v=raw['v'][j]
  assert abs(np.interp(.055,x,v[:,1])-float(r['tension']))<.005
  if float(r['pont'])>1e8 or float(r.get('abus',0))>.5:continue
  start=x[np.flatnonzero(v[:,3]>(1 if float(r['coin']) else .35))[0]] if n=='initial' else .024
  q=x[np.flatnonzero(v[:,5]>.5)[0]]
  bas=x[np.flatnonzero((x>=q)&(v[:,1]<.1))[0]]
  assert np.max(v[x>=bas,1])<.1
  yield [n,i+1,r['pont'],r['panne'],round(start*1e6,3),round((q-start)*1e6,3),round((bas-start)*1e6,3),round(np.max(v[:,6]**2)*(.99 if float(r['coin']) else 1.01),5)]
with open('temps.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('banc cas ohm panne debut_us memoire_us hors_tension_us pic_R1_W'.split())
 for n in sys.argv[2:]:w.writerows(series(n))
