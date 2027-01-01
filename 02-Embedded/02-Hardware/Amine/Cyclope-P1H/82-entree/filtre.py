"""Rejeu indépendant sous ngspice. Exécuter avec un répertoire temporaire vide."""
from pathlib import Path
import numpy as np,csv,subprocess,itertools,sys
out=Path(sys.argv[1]).resolve();out.mkdir(exist_ok=True,parents=True)
base=Path('cableH82.cir').read_text().split('.options')[0]
with open('filtre.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('direct sup edge lc cc damp peak low cap en over up down amp tvs heat fin neg pulse_J Q_C maxstep'.split())
 for direct,damp,cc,lc,edge,sup in itertools.product([0,47e-9],[1,2.2,4.7],[100e-9,220e-9,1e-6],[100e-9,2e-6],[100e-9,10e-6],[5.25,20]):
  txt='* cable H82 ngspice\n'+f'.param sup={sup} edge={edge} lc={lc} cc={cc} damp={damp}\nVgen'+base.split('Vgen')[1]
  txt+='Ctv vin 0 105p\nBneg vin 0 I=min(0,(V(vin)+.8)/.03)\n'
  if direct:txt+='Rdir vin xx .02\nLdir xx yy 1n\nCdir yy 0 47n\n'
  txt+=""".options reltol=0.0001
.save V(c) V(ov) V(uv) V(vin) I(Lcab) I(Lesl)
.tran 10n 64u 0 10n
.end
"""
  (out/'filtre.cir').write_text(txt)
  subprocess.run(['ngspice','-n','-b','-r','filtre.raw','-o','filtre.log','filtre.cir'],cwd=out,check=True,stdout=subprocess.DEVNULL)
  h,bin=(out/'filtre.raw').read_bytes().split(b'Binary:\n',1)
  data=dict(zip([x.split()[1] for x in h.decode().split('Variables:\n')[-1].splitlines()],np.frombuffer(bin,'<f8').reshape(-1,7).T))
  t,c,ov,en,v,amp,il=[data[n] for n in 'time v(c) v(ov) v(uv) v(vin) i(lcab) i(lesl)'.split()]
  assert t[-1]>=63.9999e-6
  tvs=np.maximum(0,(v-25.9)/.05)
  dt=np.diff(t);slope=np.diff(v)/dt*1e-6
  def integ(x):return np.sum((x[:-1]+x[1:])*.5*dt)
  w.writerow([direct,sup,edge,lc,cc,damp,v.max(),v[t>=32e-6].min(),c.max(),en.max(),ov.max(),slope.max(),slope.min(),amp.max(),tvs.max(),integ(il**2)*damp,np.interp(31e-6,t,v),v.min(),integ(tvs*v),integ(np.maximum(amp,0)*(t<31e-6)),dt.max()])
  f.flush()
