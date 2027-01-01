"""Comparer les critères au même périmètre et aux mêmes points de fonctionnement."""
import csv
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def key(r):return tuple(float(r[k]) for k in ('cas','R','L','MHz','rampe_ns','VIO','f'))
old={key(x):x for x in read('../103-extremes-video/cas') if x['pF']=='5.5'}
new={key(x):x for x in read('cas')}
assert old.keys()==new.keys() and len(new)==960
d=read('ecarts')
assert len(d)==120 and max(float(x['ecart_mV']) for x in d)<2
rows=[]
for freq in (10,24):
 for edge in (.6,1,2,4):
  keys=[x for x in old if x[3:5]==(freq,edge)]
  assert len(keys)==120
  for label,data in [('TXU',old),('LXC_TXU',new)]:
   t=[data[x] for x in keys]
   assert all(r['reste_ns']!='' for r in t)
   rows.append(dict(MHz=freq,rampe_ns=edge,bloc=label,capture=sum(int(x['capture']) for x in t),
    continu=sum(int(x['continu']) for x in t),min_temps=min(float(x['reste_ns']) for x in t),
    min_V=min(float(x['min_V']) for x in t),max_V=max(float(x['max_V']) for x in t)))
with open('bilan.csv','w') as f:
 w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
for data in [old,new]:
 print('Capture et continu',*[sum(int(x[k]) for x in data.values()) for k in ('capture','continu')])
