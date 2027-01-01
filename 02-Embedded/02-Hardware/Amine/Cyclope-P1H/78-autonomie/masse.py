"""Repartir des postes non arrondis disponibles H74, avec les deux lames A77."""
import csv,math
from decimal import Decimal as D
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
lines=[r for r in read('../74-masse/postes') if r['version']=='X5.5' and r['plaque']=='compacte']
def val(i):return [float(lines[i][k]) for k in ('nom_g','max_modele_g')]
assert len(lines)==15 and lines[7]['poste']=='Coque PA12' and lines[8]['poste'].startswith('Pince')
x=sum(a for a,b in map(val,range(15)))-val(8)[0]+.8868+.15
y=sum(b for a,b in map(val,range(15)))-val(8)[1]+.8868*1.12*1.10+.35
assert abs(x-45.0365)<.0001 and abs(y-54.9243)<.0001
def shell(l,h,e,t):return l*h*e-(l-2*t)*(h-2*t)*(e-2*t)
with open('masses.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('X_mm Option Pack_nom Pack_max Coque_nom Coque_max Nominal_g Max_g Incertitude_g Marge_g Pack_max_admissible_g'.split())
 for L in (105.5,104.5,103.5):
  sn=(shell(L,30,17,1)-12*15-81)*.00093
  sm=shell(L+.2,30.2,17.2,1.1)*.001
  for label,pn,pm,s in [('LP_H77',24,27,sm),('Cible23',22,23,sm),('Cible23_coque10',22,23,10),('Cible24_coque10',23,24,10)]:
   nom=x-24+pn-val(7)[0]+sn
   maxi=y-27+pm-val(7)[1]+s
   w.writerow([L,label,pn,pm,round(sn,4),round(s,4),round(nom,4),round(maxi,4),.1,round(49.9-maxi,4),round(49.9-maxi+pm,4)])
with open('contrat.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['Poste','Plafond_g','Maximum_garanti_g','Justificatif'])
 total=D('0')
 for i,r in enumerate(lines):
  name=r['poste']
  cap=D(r['max_modele_g'])
  if i==0:cap=D('23')
  if i==7:cap=D('10')
  if i==8:name='Deux lames PA11, prise captive et détails de fermeture';cap=D('1.443')
  cap=cap.quantize(D('0.001'),rounding='ROUND_CEILING')
  total+=cap
  w.writerow([name,cap,'',''])
 print('cumul par excès',total,'marge après incertitude',D('49.9')-total)
 assert total<D('49.9')
j=read('jeux')
assert len(j)==54
assert [float(r['Talon_mm']) for r in j if r['Cas']=='102540_haut' and r['Dilatation_pct']=='15' and r['PCM_mm']=='3']==[-1,0,1]
# Répartir le gain sans alléger les parois ni diminuer la plaque.
with open('contrat_parois.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['Poste','Plafond_g','Maximum_garanti_g','Justificatif'])
 total=D('0')
 for i,r in enumerate(read('contrat')):
  if i in (4,5,6):continue
  name=r['Poste']
  if i==3:name='PCBA complet, WROOM, connecteurs, composants et brasure'
  cap=D({1:'0.550',2:'1.900',3:'7.900',7:'11.435',9:'0.600'}.get(i,r['Plafond_g']))
  total+=cap
  w.writerow([name,cap,'',''])
 print('parois conservées',total,'marge après incertitude',D('49.9')-total)
 assert total<D('49.9')
