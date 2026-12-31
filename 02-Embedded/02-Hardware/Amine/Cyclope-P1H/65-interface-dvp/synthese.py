"""Contrôles des livrables sans dépendance au cache LTspice."""
import csv
from itertools import product
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
a=read('fenetres')
assert len(a)==432 and len(read('fronts'))==1287
t=max(float(x['stabilisation_ns']) for x in read('reseau'))
with open('bilan.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Mode MHz Cas Invalides Reste_positif Reste_min_ns Reste_positif_avec_sortie Reste_min_avec_sortie_ns'.split())
 for mode,freq in product(('0','1'),('12','24','48','54')):
  rows=[r for r in a if r['mode']==mode and r['MHz']==freq]
  assert len(rows)==54
  vals=[float(r['reste_ns']) for r in rows if r['reste_ns']]
  w.writerow([mode,freq,54,54-len(vals),sum(x>0 for x in vals),min(vals),sum(x>t for x in vals) if mode=='1' else '',round(min(vals)-t,4) if mode=='1' else ''])
assert len(read('broches'))==26 and sum(x['Verdict']=='ÉCART' for x in read('broches'))==6
assert len(read('reseau'))==24 and len(read('sortie'))==18
assert len(read('marges'))==576
for a,n in [(1,0),(.95,48),(.9,96)]:
 r=[x for x in read('marges') if float(x['amplitude'])==a and int(x['mode'])<2]
 assert len(r)==96 and sum(float(x['MH_ESP_mV'])<0 for x in r)==n
 assert sum(float(x['VIO_amont_min'])>=2.7 and float(x['DOVDD_min'])<2.7 for x in r)==31
