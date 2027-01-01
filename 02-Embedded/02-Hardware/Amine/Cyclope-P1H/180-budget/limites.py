"""Budget AL1 et U151 au coin de charge Capture de H174. Résistances en mΩ."""
from pathlib import Path
from itertools import product
import csv
def read(path):
 with open(path) as f:return list(csv.DictReader(f,delimiter=';'))
def write(name,header,rows):
 with open(name+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(header.split());w.writerows(rows)
r0=float(read('../161-bord/AL1-0.02.csv')[0]['R_mOhm'])
r1=float(read('../179-diagonale/AL1-0.02.csv')[0]['R_mOhm'])
k=1.1965
z=read('../174-horloge/Grille.csv')
w=read('../179-diagonale/Marges.csv')
assert len(z)==len(w)==144
rows=[];tests=[]
for a,b in zip(z,w):
 label=list(a.values())[:6];assert label==list(b.values())[:6]
 i=.0128+float(a['Aux_mA'])/1000
 for loop in (40,80):
  margin=float(b[f'Apres{loop}_mV'])
  assert abs(float(a[f'Marge{loop}_mV'])+(r0-r1)*k*i-margin)<1e-8
  # À courant imposé, deux résistances en série sont interchangeables pour la chute CC.
  budget=r1*k+175+margin/i
  for section in (1,.8):
   ron=budget-r1*k/section
   assert abs(margin+i*(175-ron+r1*k*(1-1/section)))<1e-9
   rows.append([*label,loop,section,i*1000,budget,ron,(budget-175)*section/k])
   for switch in (120,140,150,175,185,200):
    m=(ron-switch)*i
    assert abs(m-(margin+i*(175-switch+r1*k*(1-1/section))))<1e-9
    tests.append([*label,loop,section,switch,m,2716-m])
write('Bornes','XCLK PCLK Activite Charge_pF TX Bus Boucle_mOhm Section I_mA Plafond_serie_chaud_mOhm RON_max_mOhm AL1_20_max_si175_mOhm',rows)
write('Etats','XCLK PCLK Activite Charge_pF TX Bus Boucle_mOhm Section RON_mOhm Marge_IO_mV ALDO_min_mV',tests)
stat=[]
for loop,section in product((40,80),(1,.8)):
 tab=[r for r in rows if r[6:8]==[loop,section]]
 p=min(tab,key=lambda x:x[10])
 print(loop,section,'RON max',p[10], 'Rcu20 max',p[11],'cas',p[:6])
 for switch in (120,140,150,175,185,200):
  t=[r for r in tests if r[6:9]==[loop,section,switch]]
  assert len(t)==144
  stat.append([loop,section,switch,sum(x[-2]>=0 for x in t),min(x[-2] for x in t),max(x[-1] for x in t)])
write('Synthese','Boucle_mOhm Section RON_mOhm Passe_sur_144 Min_mV ALDO_min_mV',stat)
