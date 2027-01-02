"""Charge seule stationnaire et besoin de capacité à deux heures."""
import csv,math,numpy as np
from reseau240 import steady,plates
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(r)
d=[]
for r in read('../334-cuivre/Courants-J'):
 if r['Net']!='BAT' or r['Profil'] not in ('Capture_TX','Emission_soutenue','Veille'):continue
 need=float(r['Moy_A'])*2000
 for nominal in (1200,1600):
  d.append([r['Coin'],r['Profil'],nominal,need,need/nominal,nominal*.8-need,r['Filtre_OK']])
assert len(d)==30
save('Autonomie','Coin Profil Nominal_mAh Besoin_2h_mAh Fraction_requise Marge_80pct_mAh Filtre_OK',d)
out=[]
for ma in (175,200):
 for mult in (.8,1,1.2):
  for voc in (3.32,3.7,4.1):
   for r in (.14,.4):
    i=ma*.001*mult
    # Charge linéaire en courant constant. Toute la perte de conversion est placée dans le PMIC.
    cell=r*i*i
    pmic=(5-voc)*i-cell
    q=np.array([.0075,0,pmic,0,0,0,cell,0])
    assert abs(q.sum()-(5-voc)*i-.0075)<1e-10
    for p in plates:
     for air in (25,35):
      t=steady(p,0,air,q)
      out.append([ma,mult,voc,r,p,air,q.sum(),t[2],*t[3:7],max(t[3:6]),37.35-max(t[3:6])])
assert len(out)==360
save('ChargeThermique','Consigne_mA Facteur Voc_V R_ohm Kit Amb_C Puissance_W PMIC_C Face_C Point_C Peau_C Cellule_C Surface_max_C Marge_C',out)
print('Autonomie',len(d),'paliers thermiques',len(out))
