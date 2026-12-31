"""Rejeu synchronisé du réseau H64. Niveaux au connecteur vus depuis la masse ESP."""
from controle import *
import re
p=Path(sys.argv[1])/'masseH64'
h,b=p.with_suffix('.raw').read_bytes().split('Binary:\n'.encode('utf-16le'),1)
cols=[l.split()[1] for l in h.decode('utf-16le').splitlines() if l.startswith('\t')]
assert cols==['time','V(ag2)','V(av4)','V(d1)','V(dg15)','V(dv10)','V(i1)','V(io11)']
params=[dict(x.split('=') for x in s.split()) for s in re.findall(r'^\.step (.*)',p.with_suffix('.log').read_text(),re.M)]
data=np.frombuffer(b,dtype=[('t','<f8'),('v','<f4',(7,))])
refs=list(csv.DictReader(open('../64-masses-nappe/mesures.csv'),delimiter=';'))
rows=[]
for j,block in enumerate(np.split(data,np.nonzero(np.diff(abs(data['t']))<0)[0]+1)):
 ag,a,dc,dg,d,io,i=block['v'].astype(float).T
 v=i-dg
 assert abs(min(v)-float(refs[j]['imin']))<.00001
 assert all(refs[j][k]==x for k,x in params[j].items())
 for f in (1.,.95,.90):
  vh=f*v+dg
  vl=(1-f)*v+dg
  rows.append(dict(cas=j+1,**params[j],amplitude=f,
   VIO_amont_min=round(io.min(),6),DOVDD_min=round(v.min(),6),
   ratio_requis=round(np.max((.75*3.465-dg)/v),6),
   MH_ESP_mV=round(1000*(min(vh)-.75*3.465),3),ML_ESP_mV=round(1000*(.25*3.094-max(vl)),3),
   MH_TXU_mV=round(1000*(min(vh)-1.92),3),ML_TXU_mV=round(1000*(.56-max(vl)),3)))
assert len(rows)==576
save('marges',rows)
for f in (1.,.95,.90):
 a=[r for r in rows if r['amplitude']==f and int(r['mode'])<2]
 print(f,len(a),sum(r['VIO_amont_min']>=2.7 and r['DOVDD_min']<2.7 for r in a),sum(r['MH_ESP_mV']<0 for r in a),*[min(r[k] for r in a) for k in ('MH_ESP_mV','ML_ESP_mV','MH_TXU_mV','ML_TXU_mV')],max(r['ratio_requis'] for r in a))
