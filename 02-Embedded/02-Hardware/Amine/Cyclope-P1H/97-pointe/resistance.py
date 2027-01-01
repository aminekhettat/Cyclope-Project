"""Comparer le bilan résistif permanent et le minimum transitoire au capteur."""
import csv,re
from pathlib import Path
log=Path('limiteH97.log').read_text()
assert 'Total elapsed time' in log
v={k:float(x) for k,x in re.findall(r'^(\w+): [^=\n]*?=\s*([-+.\deE]+)',log,re.M)}
assert len(v)==80
with open('resistance.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('IO_mA L_nH C_nF R_mohm DC_limite_mohm DC_5mV_mohm DC_V LT_7us_V IO_min AV_min DV_min marge_mV'.split())
 for j,io in enumerate((.0128,.016)):
  for k,(ll,cc) in enumerate([(5,1000),(25,100)]):
   for m,r in enumerate((.04,.05,.075,.1,.147106)):
    n=f'n{j}{k}{m}'
    i,a,d,s=[v[x+n] for x in 'iads']
    dc=2.716-io*.425-r*(2*io+.08)
    rmax=(.016-io*.425)/(2*io+.08)
    r5=(.011-io*.425)/(2*io+.08)
    assert abs(dc-s)<.0001,(n,dc,s)
    margin=min(i-2.7,a-2.6,d-1.425)
    w.writerow([1000*io,ll,cc,*[round(x,6) for x in [r*1000,rmax*1000,r5*1000,dc,s,i,a,d,1000*margin]]])
log=Path('localH97.log').read_text()
assert 'Total elapsed time' in log
v={k:float(x) for k,x in re.findall(r'^(\w+): [^=\n]*?=\s*([-+.\deE]+)',log,re.M)}
assert len(v)==72
with open('local.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('IO_mA L_nH C_carte_IO_uF C_module_IO_uF C_module_AV_et_DV_chacun_uF IO_min AV_min DV_min marge_mV'.split())
 for j,io in enumerate((12.8,16)):
  for k,l in enumerate((5,25)):
   for m,(pcb,io_c,other_c) in enumerate([(1,.1,.1),(1.9,.1,.1),(4.7,.1,.1),(1,1,.1),(1,1,1),(1,2.2,2.2)]):
    n=f'n{j}{k}{m}'
    i,a,d=[v[x+n] for x in 'iad']
    margin=min(i-2.7,a-2.6,d-1.425)
    w.writerow([io,l,pcb,io_c,other_c,*[round(x,6) for x in (i,a,d,1000*margin)]])
