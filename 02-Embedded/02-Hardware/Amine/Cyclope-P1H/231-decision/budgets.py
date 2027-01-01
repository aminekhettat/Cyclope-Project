"""Relecture des simulations H156 et des enveloppes massiques H164."""
from pathlib import Path
import csv
def lire(name):
 with open(name+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def save(name,head,rows):
 with open(name+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(head.split());w.writerows(rows)
t=lire('../156-distribution/Boitier')
points=['Face_C','Point_C','Peau_C']
data={(r['Coin'],r['Profil'],r['Port_A'],r['Lame_mm'],int(r['Air_C'])):r for r in t if r['Revision']=='156'}
assert len(data)==128
out=[]
for (*key,air),a in data.items():
 if air!=25:continue
 b=data[(*key,35)]
 for target in (37.35,35.56):
  bounds={}
  for n in points:
   x,y=float(a[n]),float(b[n]);assert y>x
   bounds[n]=25+10*(target-x)/(y-x)
  limit=min(bounds.values())
  status='sous 25' if limit<25 else ('au-delà de 35' if limit>35 else 'dans la plage')
  out.append([*key,target,status,round(limit,3) if 25<=limit<=35 else '',min(bounds,key=bounds.get),
              *[round(max(float(p[n]) for n in points),3) for p in (a,b)],a['Cellule_C'],b['Cellule_C']])
assert len(out)==128
save('Thermique','Coin Profil Port_A Lame_mm Cible_C Position Air_limite_C Noeud Max25_C Max35_C Cellule25_C Cellule35_C',out)
for r in out:
 if r[0]=='Nominal' and r[3]=='0.0' and r[4]==37.35:print(r[1:10])
# Budget maximal disponible pour le pack à allocation hors pack inchangée.
m=lire('../164-diodes/Masse')
dm=sum(float(t['Apres_mm2'])-float(t['Avant_mm2']) for t in lire('../223-led/Surfaces'))*.035*.00896
# Borne supérieure d'ajout de cuivre d'une capsule à bouts ronds sur SDA.
dm+=(.119*(.13-.11)+3.141593*(.13**2-.11**2)/4)*.018*.00896
extra=sum(float(t['Delta_cuivre_g']) for t in lire('../230-fabricabilite/Masse'))
rows=[]
for r in m:
 mass=float(r['H164_g'])+dm
 budget=50-(mass-float(r['Pack_g']))
 rows.append([r['Cas'],r['Pack_g'],r['PCBA_avant_g'],mass,50-mass,budget,mass+extra,budget-extra])
save('Masse','Cas Pack_g PCBA_avant_g Total18_g Marge18_g Pack_max18_g Total35_g Pack_max35_g',rows)
print('Cas haut',max(rows,key=lambda x:x[3]))
assert len(rows)==9 and 55.56<max(r[3] for r in rows)<55.562
