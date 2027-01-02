"""Comparer la première commutation. N’accepter que les journaux terminés, sans échec de mesure."""
from pathlib import Path
import csv,re,hashlib,math
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
root=Path('../248-commutation')
raw=read(root/'U3H227-pointes.csv')
ref=read(root/'U3H227-demarrage.csv')
for r in ref:assert r['SHA256']==sha(root/'U3H227.cir')
assert all(307<float(r['t_us'])<310 for r in raw)
for typ,field,col in [('V(vin)','Vin_V','Minimum'),('V(vin)','Vin_V','Maximum'),('I(L1)','IL1_A','Maximum'),('V(out)','Out_V','Maximum')]:
 v=float(next(r[col] for r in ref if r['Signal']==typ and r['De_us']=='0'))
 assert any(math.isclose(float(r[field]),v,abs_tol=1e-5) for r in raw)
rows=[['H227',1,1,min(float(r['Vin_V']) for r in raw),max(float(r['Vin_V']) for r in raw),max(float(r['Out_V']) for r in raw),max(float(r['IL1_A']) for r in raw)]]
direct=read(root/'Direct-amorcage.csv')
for r in direct:assert r['SHA256']==sha('../250-temoin-u3/Direct.cir')
def value(signal,col):return float(next(r[col] for r in direct if r['Signal']==signal and r['De_us']=='307'))
rows.append(['Direct',0,0,value('V(vin)','Minimum'),value('V(vin)','Maximum'),value('V(out)','Maximum'),value('I(L1)','Maximum')])
for case in ['TEntree','TSortie']:
 path=Path(case+'.txt')
 if not path.exists():continue
 s=path.read_text()
 assert s.splitlines()[0]==sha(case+'.cir') and 'Total elapsed time:' in s and 'FAIL' not in s
 vals={k:float(v) for k,v in re.findall(r'^((?:vin|out|radio|il)_(?:min|max|fin)): [^=]+=([-+.\deE]+) ',s,re.M)}
 assert len(vals)==12 and all(math.isfinite(x) for x in vals.values())
 rows.append([case,int(case=='TEntree'),int(case=='TSortie'),vals['vin_min'],vals['vin_max'],vals['out_max'],vals['il_max']])
with open('Comparaison.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Cas L_entree L_sortie VIN_min_V VIN_max_V VOUT_max_V IL1_max_A'.split());w.writerows(rows)
for r in rows:print(r)
print('Cas couverts',len(rows),'sur 4')
