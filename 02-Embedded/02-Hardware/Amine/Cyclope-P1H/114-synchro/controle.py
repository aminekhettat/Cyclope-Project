import csv,itertools
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
a=read('cas')
assert len(a)==3888 and len({tuple(list(q.values())[:10]) for q in a})==3888
b=read('ecarts')
assert len(b)==120 and max(float(q['ecart_mV']) for q in b)<1.51
for cap,freq in itertools.product(('5.5','10'),('10','24')):
 x=[q for q in a if q['pF']==cap and q['MHz']==freq]
 assert len(x)==972
 for key,vals in [('VIO',('2.7','2.8','3.0')),('rampe_ns',('1','2','4')),('bas',('0.4','0.5','0.6'))]:
  for val in vals:
   y=[q for q in x if q[key]==val]
   assert len(y)==324
   print(cap,freq,key,val,sum(int(q['capture']) for q in y),sum(int(q['anomalie'])>0 for q in y),
    *(min((float(q[k]) for q in y if q[k]),default='NA') for k in ('setup_ns','hold_ns','min_V')),max(float(q['max_V']) for q in y))
 if cap=='5.5':
  for k in ('setup_ns','hold_ns'):
   print(min((q for q in x if q[k]),key=lambda q:float(q[k])))
b=read('rebond')
assert len(b)==120 and max(float(q['ecart_mV']) for q in b)<2.16
for rule in [lambda q:q['L']!='5',lambda q:q['rampe_ns']=='4',lambda q:q['R']=='65']:
 x=[q for q in a if q['pF']=='5.5' and q['MHz']=='10' and rule(q)]
 assert all(q['capture']=='1' for q in x)
 print(len(x),*(min(float(q[k]) for q in x) for k in ('setup_ns','hold_ns','min_V')),max(float(q['max_V']) for q in x))
