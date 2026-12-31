"""Plan de dessous et coupe à partir des enveloppes de composants."""
import csv
rows=list(csv.DictReader(open('corps.csv'),delimiter=';'))
s=['''<svg xmlns="http://www.w3.org/2000/svg" width="1020" height="580" viewBox="0 0 1020 580">
<rect width="1020" height="580" fill="#f3f6f7"/><g font-family="sans-serif" fill="#173650">
<text x="54" y="46" font-size="25" font-weight="bold">Cyclope P1G 75   /   Carte de commande   •   34 × 8 mm</text>
<text x="54" y="80" font-size="16">Projection des composants du dessous à travers la carte. X croît de l’optique vers la batterie.</text>
<rect x="54" y="105" width="918" height="216" rx="4" fill="#126c66"/>''']
def rect(x,y,w,h,c):
 s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{c}"/>')
def label(x,y,t,col='#173650',size=14):
 s.append(f'<text x="{x}" y="{y}" text-anchor="middle" fill="{col}" font-size="{size}">{t}</text>')
for y in [105,283.2]:
 start=58
 for a,b in ([(61.84,64.44),(71.24,73.84),(89,89)] if y==105 else [(89,89)]):
  rect(54+(start-55)*27,y,(a-start)*27,37.8,'#5d9c94');start=b
for r in rows:
 x,y,w,h=[float(r[k]) for k in ['x','y','dx','dy']]
 X=54+(x-55)*27;Y=105+(4-y)*27
 ref=r['ref'];color={'U':'#163450','R':'#b0d5da','C':'#efd4b3','J':'#ffd36a'}[ref[0]]
 rect(X-w*13.5,Y-h*13.5,w*27,h*27,color)
 label(X,Y+4,ref,'white' if ref.startswith('U') else '#153342',13)
label(806,219,'Zone libre sous la touche marche','white',16)
label(513,351,'Bandes vert clair indicatives = appuis latéraux hors dégagements')
label(286,394,'Coupe verticale au niveau du boîtier U1',size=17)
rect(60,415,450,30,'#126c66')
rect(214,445,121,43.5,'#163450')
label(274,473,'U1','white')
rect(60,520,450,38,'#d4b989')
label(285,545,'Volume nominal de cellule')
label(275,509,'1,05 mm')
for i,t in enumerate(['Jeu initial sous la carte    2,50 mm','Hauteur réservée à U1    1,45 mm','Après 1 mm de déplacement    0,05 mm','Flexion, isolant et tolérances à mesurer']):
 label(760,421+i*37,t,size=16)
open('integration.svg','w').write(''.join(s)+'</g></svg>')
