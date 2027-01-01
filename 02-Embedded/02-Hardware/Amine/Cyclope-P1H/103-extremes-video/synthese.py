"""Conserver une ligne par tension, excursion et premier récepteur."""
from controle import *
assert max(errors)<.03
with open('ecarts.csv') as f:tests=list(csv.DictReader(f,delimiter=';'))
assert len(tests)==120 and max(float(t['ecart_mV']) for t in tests)<1.4
rows=[]
for cap,rail,f in itertools.product((10,5.5),(2.7,2.8,2.884,3.),(.9,.95,1)):
 a=match(pF=cap,VIO=rail,f=f)
 assert len(a)==80
 rows.append(dict(pF=cap,VIO=rail,VOH=f,DC_mV=a[0]['DC_mV'],captures=sum(int(q['capture']) for q in a),
  continu=sum(int(q['continu']) for q in a),absences_ou_rebonds_PCLK=sum(q['anomalie']>0 for q in a),
  fenetre_negative=sum(q['reste_ns']!=None and q['reste_ns']<=0 for q in a)))
with open('tensions.csv','w') as f:
 w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
for cap in (10,5.5):
 for freq in (10,24):
  a=match(pF=cap,MHz=freq,rampe_ns=4)
  print(cap,freq,[(int(x['R']),x['L'],x['VIO'],x['f']) for x in a if x['min_V']<-.3][:4],sum(x['min_V']<-.3 for x in a))
