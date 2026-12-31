import csv
from pathlib import Path
def rows(f):
 with open(f,encoding='utf-8-sig') as file:return list(csv.DictReader(file,delimiter=';'))
a=rows('../32-preavis/projection.csv')
with open('projection.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('base ref code MPN etude'.split())
 for arch in ['Ac','B']:
  ps={r['repère']:[r['code'],r['MPN'],'H32 T3'] for r in a if r['base']==arch and r['variante']=='T3'}
  assert len(ps)==118
  ps['J3']=['C5118705','BM03B-ACHSS-GAN-ETF(LF)(SN)','H35']
  if arch=='B':
   del ps['R93']
   ps['R92']=['C25744','0402WGF1002TCE','H35']
  print(arch,len(ps),len(set(x[0] for x in ps.values())))
  for ref in sorted(ps):w.writerow([arch,ref,*ps[ref]])
# Dessin coté en coupe. Les deux axes ont la même échelle.
out=['<svg xmlns="http://www.w3.org/2000/svg" width="1060" height="596" viewBox="0 0 1060 596"><rect width="100%" height="100%" fill="#f3f6fa"/>']
def label(x,y,t,size=16,color='#102f49',wt=400):
 out.append(f'<text x="{x}" y="{y}" fill="{color}" font-family="DejaVu Sans" font-weight="{wt}" font-size="{size}">{t}</text>')
def rect(x,y,w,h,c):
 out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
label(35,42,'Cyclope GEN3   /   J3 et pack 1S',26,wt=700)
label(35,73,'Coupe XY • maquette H35 • millimètres • enveloppes projetées',17)
from trajet import pts
def X(x):return 30+x*10
def Y(y):return 185-10*y
def box(x,X1,y,Y1,c):rect(X(x),Y(Y1),(X1-x)*10,(Y1-y)*10,c)
for y in [-8,7]:box(0,100,y,y+1,'#33526b')
box(99,100,-7,7,'#33526b')
box(9,51,3.3,4.3,'#006c6d')
box(19.85,24.15,4.3,5.7,'#aa4039')
box(19,37,.2,3.3,'#a5bacd')
box(18,50,-1.5,-1,'#617888')
box(49.5,50,-7,-1.5,'#617888')
box(54,56,-4.8,5.6,'#dd8138')
box(56,98,-6.45,6.45,'#f8d7a8')
box(56,98,-5.1,5.9,'#94d9c6')
box(54,80,-5.9,-5.2,'#aa4039')
p=' '.join(f'{X(x):.2f},{Y(y):.2f}' for x,y,z in pts(0,6.4,-.35))
out.append(f'<polyline points="{p}" fill="none" stroke="#aa4039" stroke-width="6.3"/>')
label(74,180,'J3',15,'#aa4039',700);label(232,175,'ESP32-S3',14)
label(653,180,'LP112442 • 1 250 mAh',20,wt=700)
label(658,209,'42 × 24 × 11 mm nominaux')
label(35,302,'Rouge   J3, faisceau et CTN',16,'#aa4039',700)
label(395,302,'Orange   protection et hypothèse de gonflement de 10 %',16,'#9b4800')
label(35,353,'Jeux minimaux calculés',21,wt=700)
for j,(n,v) in enumerate([('Poche et sonde, avec réserves',.05),('Fil 3 vers USB',.212),('Fil 1 vers C3',.2157),('Fils vers coque',.257)]):
 y=391+39*j;label(35,y,n)
 rect(358,y-14,480,16,'#d7e2eb');rect(358,y-14,1600*v,16,'#aa4039' if not j else '#006c6d')
 label(860,y,(f'{v:.3f} mm').replace('.',','),17,wt=700)
label(35,565,'Jeux statiques. Fixation, débattement des fils, tolérances du pack et étanchéité à qualifier.',16)
Path('coupe.svg').write_text(''.join(out)+'</svg>')
