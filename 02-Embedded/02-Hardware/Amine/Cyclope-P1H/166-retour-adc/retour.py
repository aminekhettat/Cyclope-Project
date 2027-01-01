"""Étude de défaut en stationnaire et en charge de V33 initialement vide."""
import csv
from pathlib import Path
from itertools import product
def read(name):
 with open(name) as f:return list(csv.reader(f,delimiter=';'))[1:]
nets={(r[0],r[1]):r[-1] for r in read('../154-chgled/connexions.csv')}
boards={rev:{r[1]:r[2] for r in read(path+'/BOM.csv')} for rev,path in [(164,'../154-chgled'),(165,'../165-adc')]}
parts=boards[165]
caps=[name for (name,p),n in nets.items() if n=='V33' and name.startswith('C') and p=='1']
assert len(caps)==15 and all(nets[n,'2']=='GND' for n in caps)
C=sum({'100n':.1,'100 nF':.1,'22u':22,'10u':10}[parts[n]] for n in caps)
assert abs(C-77.1)<1e-8
assert [nets[n,p] for n in ['R9','R10'] for p in ('1','2')]==['V33','FB','FB','GND']
assert parts['R9']=='280k' and parts['R10']=='49k9'
rows=[];lines=['H166 ADC vers V33 - modele de sensibilite sans garantie de clamp',
'.options method=gear reltol=1e-6 numdgt=10 plotwinsize=0','.tran 0 2.01 0 200u']
for rev,count,offset,load,frac in product([164,165],[1,2],[.2,.5],[1e3,1e4,1e5,1e12],[.25,1.]):
 tol=.01 if rev==164 else .001
 top=boards[rev]['R35']
 assert boards[rev]['R36']==top and boards[rev]['R26']==boards[rev]['R37']
 hi={'10k':1e4,'24k9 0.1%':24900}[top]*(1-tol)
 lo=10000*(1+tol)
 v=2.884*lo/(hi+lo);r=(hi*lo/(hi+lo)+100)/count
 q=1/(1/load+1/329900)
 tag=str(len(rows)+1)
 rows.append([tag,rev,count,offset,load,frac,C*frac,v,r,q])
 lines.extend([f'V{tag} u{tag} 0 PWL(0 0 10m 0 10.1m 2.884 1.01 2.884 1.0101 0)',
 f'Rh{tag} u{tag} a{tag} {hi/count}',f'Rl{tag} a{tag} 0 {lo/count}',
 f'B{tag} a{tag} p{tag} I=max(0,(V(a{tag})-V(p{tag})-{offset})*{count}/100)',
 f'C{tag} p{tag} 0 {C*frac}u',f'Rf{tag} p{tag} 0 329900',f'Rz{tag} p{tag} 0 {load}',
 f'.meas tran a{tag} FIND V(p{tag}) AT 110m',f'.meas tran b{tag} FIND V(p{tag}) AT 1.01',
 f'.meas tran c{tag} FIND V(p{tag}) AT 2.01'])
with open('Cas.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Cas Rev Ponts Decalage_V Charge_ohm Fraction Capacite_uF Source_V Serie_ohm Shunt_ohm'.split());w.writerows(rows)
Path('Retour.cir').write_text('\n'.join(lines+['.end','']))
