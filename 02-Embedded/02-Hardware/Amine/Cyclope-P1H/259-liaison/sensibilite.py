"""Modifier seulement la capacité effective, la résistance et l'inductance de C22."""
from pathlib import Path
import itertools
exec(Path('transfert.py').read_text().split('res=[]')[0])
rows=[]
for bias,esr,esl in itertools.product([.25,.5,1],[.005,.02,.05],[.25,.5,1]):
 a,b=[run(name,1,bias,esr,esl) for name in ('V1','C22')]
 for x,y in zip(a,b):
  assert x[2:4]==y[2:4]
  rows.append([bias,esr,esl,*x[2:4],x[4],y[4],1000*(y[4]-x[4]),x[5],y[5],x[8],y[8]])
assert len(rows)==135
save('Sensibilite','Fraction ESR_ohm ESL_nH De_us A_us V1_min_V C22_min_V Gain_mV V1_max_V C22_max_V V1_pic_A C22_pic_A',rows)
for a,b in [(555,599.9),(600,600.1),(600,603)]:
 data=[r[7] for r in rows if r[3:5]==[a,b]]
 print(a,b,min(data),max(data),sum(x>0 for x in data))
