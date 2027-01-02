import csv,math
from pathlib import Path
def table(path,key):
 with path.open() as f:
  rows=list(csv.DictReader(f,delimiter=';'))
 index={tuple(t[n] for n in key):t for t in rows}
 assert len(index)==len(rows)
 return index
for nom,keys,fields,count in [
 ('Boucles',['Boucle','Element'],['Aller_mm','Retour_mm','Transitions','Lfin_nH','Induit_mV'],19),
 ('Banques',['Boucle','Fraction','Front_ns','Mutuelles'],['Leq_nH','Pic_mV','Marge_mV'],56)]:
 a,b=[table(folder/(nom+'.csv'),keys) for folder in (Path('../233-boucles'),Path('.'))]
 assert a.keys()==b.keys() and len(a)==count
 with open('Comparaison'+nom+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n')
  w.writerow(keys+[s+'_'+k for k in fields for s in ('H227','H333','Delta')])
  for key in a:
   for name in ('Budget_mV','Front_ns','Delta_A','Condensateurs'):
    assert a[key].get(name)==b[key].get(name)
   line=list(key)
   for field in fields:
    u,v=float(a[key][field]),float(b[key][field])
    assert math.isfinite(v-u)
    line.extend((u,v,v-u))
   w.writerow(line)
