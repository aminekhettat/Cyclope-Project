"""Qualifier un journal terminé, y compris si PG est resté bas. Aucune relance."""
import csv,hashlib,math,re,sys
from pathlib import Path
from collections import Counter
cases=sys.argv[1:] or ['U3H227']
rows=[]
for name in cases:
 assert name in ['U3H227','U3V1','U3V2','U3C22','Direct','Entree','Sortie']
 base=Path('.' if name.startswith('U3') else '../250-temoin-u3')
 log=(base/(name+'.txt')).read_text()
 assert log.splitlines()[0]==hashlib.sha256((base/(name+'.cir')).read_bytes()).hexdigest()
 assert 'Total elapsed time:' in log
 cmds=re.findall(r'^\.meas tran (\w+) ',(base/(name+'.cir')).read_text(),re.M)
 hits=re.findall(r'^(\w+): .*?=([-+.\deE]+) (?:FROM|at|AT) ',log,re.M)
 hits=[(k,v) for k,v in hits if k!="pgon"]+[( "pgon",v) for v in re.findall(r"^pgon: .*? AT ([-+.0-9eE]+)",log,re.M)]
 fail=re.findall(r'^Measurement "(\w+)" FAIL',log,re.M)
 assert len(cmds)==12 and Counter(cmds)==Counter([k for k,v in hits]+fail),(cmds,hits,fail)
 d={k:float(v) for k,v in hits}
 assert all(math.isfinite(v) for v in d.values())
 if name=='U3H227':
  assert fail==['pgon']
  for f,k,p in [('demarrage','dem','V(out)'),('demarrage','bobine','I(L1)')]:
   with open(name+'-'+f+'.csv') as stream:
    witness=next(r for r in csv.DictReader(stream,delimiter=';') if r['Signal']==p and r['De_us']=='0')
    assert math.isclose(d[k],float(witness['Maximum']),abs_tol=1e-8)
  with open(name+'-paliers.csv') as stream:
   samples=[r for r in csv.DictReader(stream,delimiter=';') if r['De_us'] in ('600.1','650')]
   assert len(samples)==2 and max(float(r['Charge_max_A']) for r in samples)<.0024
 ok=not fail and 0<d['pgon']<.00055 and min(d['local'],d['creux'],d['mini'])>=2.8
 print(name,'échec',fail,'comparaison admissible',ok)
 rows.append([name,len(hits),' '.join(fail),int(ok),*[d.get(k,'') for k in cmds]])
with open('Qualification.csv','w') as stream:
 w=csv.writer(stream,delimiter=';',lineterminator='\n');w.writerow(['Cas','Mesures','Echecs','Preselection',*cmds]);w.writerows(rows)
