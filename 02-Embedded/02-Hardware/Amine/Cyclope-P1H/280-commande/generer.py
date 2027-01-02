"""Impulsion conditionnelle sur EN_CORE au retour du rail logique."""
import csv,hashlib
from pathlib import Path
def read(n):
 with open(n) as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(r)
if __name__=='__main__':
 root=Path('../278-perte-v33')
 assert hashlib.sha256((root/'Perte.cir').read_bytes()).hexdigest()==(root/'Perte.txt').read_text().splitlines()[0]
 params=read(root/'Conditions.csv');meas=read(root/'Mesures.csv')
 rows=[];lines=['* H280 Conditional EN under partial supply','.include TLV75515P_TRANS.lib',
 '.model diode D(Is=90n N=1 Rs=.18 Eg=.69)','.options method=gear reltol=.0005 numdgt=12',
 '.tran 0 240u 0 100n']
 for case,expose in [(0,'retour'),(1,'retour'),(1,'reserve'),(1,'vide')]:
  r=params[case];m=meas[case]
  assert m['Carte']=='H227' and m['Cas']==r['Cas']==str(case)
  v=float(m['VINfin_V']) if expose!='vide' else 0
  for pulse in [0,5,20,100]:
   j=len(rows)
   rows.append([j,case,expose,r['C155_uF'],v,pulse])
   a,b,k,i,o,z,n,en=[p+str(j) for p in 'abkiozne']
   lines.extend([f'Ven{j} {en} 0 PWL(0 0 20u 0 20.01u {1.2 if pulse else 0} {20.01+(pulse or .001)}u {1.2 if pulse else 0} {20.02+pulse}u 0)',
       f'Vsrc{j} {a} 0 PWL(0 0 5u 0 15u {0 if expose=="reserve" else 1.5})',
       f'Rs{j} {a} {b} '+r['Rs_ohm'],f'D{j} {b} {k} diode',f'Ri{j} {k} {i} '+r['Ri_ohm'],
       f'Ci{j} {i} 0 '+r['C155_uF']+'u Rser=30m',
       f'.ic V({i})={v} V({o})=0 V({z})=0',
       f'Bl{j} {i} 0 I=10u*limit(V({i})/.1,0,1)',
       f'Xreg{j} {en} 0 {i} {o} {n} TLV75515P_TRANS',f'Co{j} {o} 0 1.1u Rser=20m',
       f'Rd{j} {o} {z} '+r['Rd_ohm'],f'Cm{j} {z} 0 1u Rser=20m',f'Rl{j} {z} 0 10000'])
   for f,q in [('depart',f'FIND V({i}) AT=19u'),('avant',f'FIND V({z}) AT=19u'),
     ('pic',f'MAX V({z}) FROM=20u TO=240u'),('local',f'MAX V({o}) FROM=20u TO=240u'),
     ('vin',f'MIN V({i}) FROM=20u TO=240u'),('fin',f'FIND V({z}) AT=239u'),
     ('alim',f'INTEG (-I(Vsrc{j})) FROM=20u TO=240u'),('inverse',f'MAX V({o},{i}) FROM=20u TO=240u')]:
    lines.append(f'.meas tran m{j}_{f} '+q)
 save('Conditions','Cas H278 Source C155_uF Initial_V Duree_us',rows)
 p=Path('Reprise.cir');body='\n'.join(lines+['.end',''])
 if p.exists():assert p.read_text()==body
 else:p.write_text(body)
