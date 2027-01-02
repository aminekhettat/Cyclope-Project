"""Grammes. Les coins hauts sont des enveloppes de calcul, sans engagement fournisseur."""
import csv,math
from pathlib import Path
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split())
  for x in r:assert len(x)==len(h.split());w.writerow(x)
layers=read('Faces')
assert len(layers)==4
d={r['Couche']:float(r['Cuivre_mm2']) for r in layers}
for r in read('../230-fabricabilite/Masse'):assert abs(d[r['Couche']]-float(r['Surface_mm2']))<.5
area=float(layers[0]['Plan_mm2'])
cut=float(layers[0]['Percage_mm2'])
assert abs(area-1034.275)<.001
pcb=[];product=[]
for stack in ('18','35'):
 for mode in ('Nominal','Contour_haut','Plein'):
  upper=mode!='Nominal'
  th,rho,fin,pl,ext=(1.1,1.95,.15,25,40) if upper else (1,1.85,.07,18,35)
  inner=(20 if stack=='18' else 40) if upper else int(stack)
  # Les surfaces hors contour nominal sont entièrement couvertes en cuivre au coin haut.
  extra=.4*(51.5+20.45)+.16 if upper else 0
  cols=[r for r in read('Parois') if float(r['Metal_um'])==pl]
  assert len(cols)==4
  tube=float(cols[0]['Section_mm2'])*th
  sheet=sum((ext if r['Couche'] in ('F.Cu','B.Cu') else inner)*(float(r['Feuille_nette_mm2'])+extra)/1000 for r in cols)
  volume=(area+extra-cut)*th
  if mode=='Plein':
   # Remplissage intégral, aucun crédit de perçage, parois comptées en excès.
   volume=(area+extra)*th
   sheet=(area+extra)*2*(ext+inner)/1000
  cu=(sheet+tube)*.00896
  fr=(volume-sheet-tube)*rho*.001
  total=cu+fr+fin
  pcb.append([stack,mode,th,ext,inner,pl,sheet,tube,cu,fr,fin,total])
  for kit in ('sans','plan','mince','courte','compacte'):
   parts=[r for r in read('../74-masse/postes') if r['version']=='X5.5' and r['plaque']==kit]
   assert len(parts)==15
   weights=[float(r['max_modele_g' if upper else 'nom_g']) for r in parts]
   assert parts[8]['poste'].startswith('Pince') and parts[3]['poste'].startswith('PCB nu')
   weights[8]=.8868*1.12*1.10+.35 if upper else .8868+.15
   if kit=='compacte':assert abs(sum(weights)-(54.9243 if upper else 45.0365))<.0001
   weights[3]=total
   weights[6]+=51*(.010 if upper else .005)
   pcba=sum(weights[3:7])
   for pack in ([23,27] if upper else [22,24]):
    weights[0]=pack
    physical=sum(weights)+.020
    budget=physical+.100
    product.append([stack,mode,kit,pack,pcba,physical,budget,50-budget,50-budget+pack,50-budget+weights[7]])
save('Carte','Interne_um Cas Epaisseur_mm Ext_um Int_um Paroi_um Feuilles_mm3 Parois_mm3 Cuivre_g Dielectrique_g Finition_g PCB_nu_g',pcb)
save('Produit','Interne_um Cas Kit Pack_g PCBA_g Produit_g Avec_mesure_g Marge_g Pack_limite_g Coque_limite_g',product)
for r in product:
 if r[2]=='compacte' and r[3] in (24,23):print(r)
budget=[]
for stack,mode,kit,pack,pcba,physical,with_scale,margin,plim,slim in product:
 if mode=='Nominal':continue
 fab={'18':'J','35':'P'}[stack]
 def match(x):return x['Fab']==fab and x['Coin']=='Chaud' and x['Plaque']==kit and float(x['Air_mm'])==0 and x['Amb_C']=='35'
 therm,=[x for x in read('../240-contact/Cycles') if match(x)]
 cap,=[x for x in read('../240-contact/Cadence') if match(x) and x['Cible_C']=='37.35']
 maximum=float(therm['Surface_max_C'])
 assert abs(maximum-float(cap['Capture_C']))<.0001
 shell0,=[float(x['max_modele_g']) for x in read('../74-masse/postes') if x['version']=='H70' and x['plaque']==kit and x['poste']=='Coque PA12']
 budget.append([stack,mode,kit,pack,margin,slim-shell0,slim-10,maximum,37.35-maximum,therm['Cellule_C'],cap['Images_s']])
save('Couplage','Interne_um Cas Kit Pack_g Marge_X55_g Marge_coque100_g Marge_coque10g_g Surface_X55_C Marge_X55_C Cellule_X55_C Cadence_X55_Hz',budget)
assert len(budget)==40 and max(x[8] for x in budget)<0
assert all(x[4]<0 for x in budget if x[3]==27)
