"""Perte commune V33 et EN. Réseau local du cœur ramené à la masse U153."""
import csv
from pathlib import Path
def z(n,m,a,b):
 r={r['Port']:r for r in csv.DictReader(open('../232-courant/J-'+n+'-'+m+'-Z.csv'),delimiter=';')}
 return float(r[a][b])*.0011965
def g(a,b):return z('GND','0.14',a,b)
gd=g('ldo','ldo');gc=g('coeur','coeur');mut=g('coeur','ldo')
assert abs(mut-g('ldo','coeur'))<1.e-9
rs=z('V33','0.11','coeur','coeur')+gd
ri=z('VIN_D','0.04','coeur','coeur')
rd=z('DVDD','0.04','coeur','coeur')+gc+gd-2*mut+.047074
print(rs,ri,rd)
lines=['* H278 V33 collapse with common enable and core LDO','.include TLV75515P_TRANS.lib',
'.model diode D(Is=90n N=1 Rs=.18 Eg=.69)',
'.options method=gear reltol=.001 numdgt=10','.tran 0 5m 0 1u']
rows=[]
for desc,dur,leak,short in [('rapide',2,10,False),('lent',200,10,False),('fuite',2,300,False),('court',2,10,True)]:
 for board,cap in [('H227',1.1),('V2',2.)]:
  for ci,load in [(.47,10000), (1,10000),(1,18.75)]:
   j=len(rows)
   rows.append([j,desc,board,dur,leak,ci,cap,1,load,rs,ri,rd])
   s,a,k,i,o,m,n=[f'{p}{j}' for p in 'sak iomn'.replace(' ','')]
   lines.extend([f'Vsrc{j} {s} 0 PWL(0 3.094 1m 3.094 {1000+dur}u 0)',
    f'Rs{j} {s} {a} {rs}',f'D{j} {a} {k} diode',f'Ri{j} {k} {i} {ri}',
    f'Ci{j} {i} 0 {ci}u Rser=30m',
    f'Bl{j} {i} 0 I={leak}u*limit(V({i})/.1,0,1)',
    f'Xreg{j} {s} 0 {i} {o} {n} TLV75515P_TRANS',
    f'Co{j} {o} 0 {cap}u Rser=20m',f'Rd{j} {o} {m} {rd}',
    f'Cm{j} {m} 0 1u Rser=20m',f'Rl{j} {m} 0 {load}'])
   if short:lines.append(f'Rf{j} {a} {k} 10m')
   for name,q in [('depart',f'FIND V({m}) AT=990u'),('entree',f'FIND V({i}) AT=990u'),
     ('ecart',f'MAX V({o},{i}) FROM=1m TO=5m'),('inverse',f'MAX I(Vsrc{j}) FROM=1m TO=5m'),
     ('reste',f'FIND V({m}) AT=4.99m'),('t90',f'WHEN V({m})=90m FALL=1'),
     ('retour',f'INTEG I(Vsrc{j}) FROM={1000+dur}u TO=5m'),('seuil',f'FIND V({i}) AT=4.99m')]:
    lines.append(f'.meas tran m{j}_{name} '+q)
with open('Conditions.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Cas Profil Carte Pente_us Fuite_uA C155_uF Cpcb_uF Cmodule_uF Charge_ohm Rs_ohm Ri_ohm Rd_ohm'.split());w.writerows(rows)
p=Path('Perte.cir');body='\n'.join(lines+['.end',''])
if p.exists():assert p.read_text()==body
else:p.write_text(body)
