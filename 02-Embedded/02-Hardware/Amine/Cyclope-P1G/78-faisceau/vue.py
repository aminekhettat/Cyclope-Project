import csv,html
from pathlib import Path
from collections import defaultdict
pts=defaultdict(list)
for r in csv.DictReader(open('axes.csv'),delimiter=';'):
 pts[r['touche']].append(tuple(float(r[k]) for k in 'xyz'))
a=['<svg xmlns="http://www.w3.org/2000/svg" width="1180" height="650" viewBox="0 0 1180 650"><rect width="1180" height="650" fill="#f3f6fa"/>']
def label(x,y,t,size=16,c='#183850',weight=500):
 a.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{size}" font-weight="{weight}" fill="{c}">{html.escape(t)}</text>')
def xy(p):
 x,y,z=p
 return (65+(x-25)*17+8*y,402-z*16+6*y)
def path(ps,col,w):
 p=' '.join('%.2f,%.2f'%xy(t) for t in ps)
 a.append(f'<polyline points="{p}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>')
label(35,42,'Cyclope GEN3    /    Faisceau de surveillance et de commande',25,weight=700)
label(35,76,'Projection oblique des axes Blender   •   10 conducteurs   •   cotes en mm',17)
for y in [-3.9,3.9]:
 path([(52.9,y,9.95),(52.9,y,14.2)],'#abb8c7',3)
for z in [10.14,11.6,12.08]:path([(52.9,-3.9,z),(52.9,3.9,z)],'#abb8c7',2)
label(448,138,'Cloison',15)
path([(25,2.52,7),(51,2.52,7),(51,2.52,-10)],'#b9cad3',3)
label(42,257,'Principale',15)
label(582,145,'Touches',15)
for x,t in [(725,'Départ'),(830,'Arrivée'),(926,'Signal'),(1049,'Axe')]:label(x,158,t,16,weight=700)
for i,r in enumerate(csv.DictReader(open('liaisons.csv'),delimiter=';')):
 j=r['vers'];p=pts[j];c=['#c64122','#273749','#ca8000','#2375b7'][i] if i<4 else ('#637484' if i%2 else '#008177')
 path(p,'white',8);path(p,c,5)
 for end in (p[0],p[-1]):
  x,y=xy(end);a.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{c}" stroke="white"/>')
 y=194+35*i
 a.append(f'<rect x="694" y="{y-11}" width="19" height="7" rx="3" fill="{c}"/>')
 for x,t in zip((725,830,926,1049),(r['depuis'],j,r['signal'],r['axe_mm'].replace('.',','))):label(x,y,t,16,c)
label(35,618,'Les longueurs suivent les axes. Ajouter les terminaisons et le jeu de montage après essai sur gabarit.',16)
a.append('</svg>');Path('faisceau.svg').write_text(''.join(a))
