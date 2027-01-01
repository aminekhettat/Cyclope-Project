"""Recouper les décharges par RC et vérifier les transitions observées de H60."""
import csv,math,re
from pathlib import Path
import defaut,retours
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
def values(name):
 s=Path(name+'H106.log').read_text()
 assert 'Total elapsed time:' in s and 'failed' not in s.lower()
 d={k:float(x) for k,x in re.findall(r'^(\w+): [^=\n]*?=\s*([-+.\deE]+)',s,re.M)}
 for k,t in re.findall(r'^(\w+): [^\n]+ AT ([-+.\deE]+)',s,re.M):d[k]=float(t)
 return d
v=values('coeur')
a=[]
for x in defaut.cases():
 j=x['n']
 w={n:round(v[n+str(j)],6) for n in ('init','creux','bas','retour','arm','reset','un','deux')}
 det=x['PG'] and x['local']<x['seuil']
 assert w['init']>3.2 and w['deux']>2.6
 assert (w['arm']<.1)==(w['retour']<.1)==(w['reset']<.1)==(w['un']<.1)==bool(det)
 delay=None
 if det:
  assert abs(w['bas']-3.3*300/10300)<.001
  delay=round(1e6*v['fin'+str(j)]-(5+10*.075/(1.5-x['capteur'])),4)
  assert delay>0
 a.append(dict(**x,**w,bloque=int(det),retard_1425_us=delay))
save('coeur',a)
print('Détections avec PG',sum(x['bloque'] for x in a),'sur 10')
v=values('v33');assert len(v)==216
b=[]
for x in retours.cases():
 j=x['n'];r=x['R'];c=x['C'];k=x['pads']/1550
 t=v['seuil'+str(j)]*1e6;final=v['fin'+str(j)];pk=v['pic'+str(j)];q=v['charge'+str(j)]
 assert abs(t-r*c*math.log(3.3/3))<.015
 if x['io']=='maintien':
  # Après l'entrée en conduction, constante de temps et asymptote du nœud chargé.
  dt=1e4-r*c*math.log(3.3/2.584)
  tau=c/(1/r+k);dc=2.584*k/(1/r+k)
  end=dc+(2.584-dc)*math.exp(-dt/tau)
  charge=k*(2.584-dc)*(dt-tau*(1-math.exp(-dt/tau)))
  assert abs(end-final)<.00001 and abs(k*(2.584-end)-pk)<1e-6 and abs(1e6*q-charge)<.002
 b.append(dict(**x,seuil_3V_us=round(t,4),pic_mA=round(1e3*pk,5),charge_uC=round(1e6*q,6),V33_10ms=round(final,7)))
save('injection',b)
for mode in ('maintien','coupure','rapide'):
 g=[x for x in b if x['io']==mode]
 print(mode,'maxima',*[max(x[k] for x in g) for k in ('pic_mA','charge_uC','V33_10ms')])
