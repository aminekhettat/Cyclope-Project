"""Étude du couplage des retours J2.10 et J2.23, sans présumer le schéma interne."""
import csv,sys
import numpy as np
sys.path.insert(0,'../184-fronts')
import rc
def lire(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
a,tie,step=map(float,sys.argv[1:])
rs=.175+.0011965*float(lire('../179-diagonale/AL1-0.02.csv')[0]['R_mOhm'])
rd=.023537
ra=a*.00117685
for s in rc.lines:
 if s[0]=='Iav':
  assert s[2]=='ga' and float(s[3])==.035
  s[2]='ag'
rc.lines.append(['Ranalog','ag','ga',str(ra)])
rc.lines.append(['Rinterne','ret','ag',str(tie/1000)])
rc.nodes.append('ag')
# Le dernier signal doit rester nul. Le courant de ag vers ga provient du capteur et du pont.
d=rc.vec('ret','gi')/rd
analog=rc.vec('ag','ga')/ra
cross=rc.vec('ret','ag')/(tie/1000)
rc.out=np.array([rc.vec('ji','ret'),d,analog,cross,-cross,analog-cross])
v=rc.sim(rs,step,1)
assert abs(v[9]-.035)<1e-8
assert v[5]>0 and v[6]>0
if tie>=1e10:
 ref=lire('../184-fronts/RC-179-0.125-1.0.csv')
 assert max(abs(v[j]-float(ref[j]['V'])) for j in range(5))<1e-10
row=[a,tie,step,*[(v[i]-2.705)*1e6 for i in [0,1,2,4,10]],*[1000*x for x in (v[5],v[6],v[7],-v[8],v[9])]]
print(row)
with open(f'Essai-{a:g}-{tie:g}-{step:g}.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('J23_mOhm Pont_mOhm Pas_ns Repos_uV Bref_uV Long_uV Min_uV Moyenne_uV J10min_mA J23min_mA Pont_min_mA Pont_max_mA KCLmin_mA'.split());w.writerow(row)
