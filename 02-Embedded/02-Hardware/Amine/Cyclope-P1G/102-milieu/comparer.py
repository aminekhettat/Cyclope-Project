"""Comparer les essais appariés par paramètres et dessiner les résultats."""
import csv
from pathlib import Path
def read(p):
 def key(r):return tuple(float(r[x]) for x in ('panne','pont','bouton','coin','alim'))
 with open(p) as f:a={key(r):r for r in csv.DictReader(f,delimiter=';')}
 assert len(a)==216
 return a
avant=read('../99-redondance/double.csv')
apres=read('milieu102.csv')
assert avant.keys()==apres.keys()
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="395" viewBox="0 0 960 395"><rect width="960" height="395" fill="#f3f6fa"/><g font-family="DejaVu Sans" fill="#17344c">']
def txt(x,y,s,size=17):
 svg.append(f'<text x="{x}" y="{y}" font-size="{size}">{s}</text>')
def line(x,y,x1,y1,color='#17344c'):
 svg.append(f'<path d="M{x} {y} L{x1} {y1}" stroke="{color}" stroke-width="3"/>')
for i,b in enumerate((avant,apres)):
 x=34+i*478
 txt(x,38,['99   Deux branches séparées','102   Point milieu commun'][i],23)
 for y in (90,190):
  line(x+35,y,x+350,y)
  for t in (135,155,230,250):line(x+t,y-20,x+t,y+20)
  for t in (135,230):line(x+t+1.5,y,x+t+18.5,y,'#f3f6fa')
 for t in (35,350):line(x+t,90,x+t,190)
 txt(x+6,146,'+',24);txt(x+364,146,'−',24)
 if i:line(x+191,90,x+191,190,'#008779')
 txt(x+119,65,'10 µF');txt(x+218,65,'10 µF')
 txt(x+119,226,'10 µF');txt(x+218,226,'10 µF')
 refus=sum(float(r['abus'])>.5 for k,r in b.items() if k[1]==1e9 and 1<=k[0]<=4)
 court=[r for k,r in b.items() if k[1]==100 and k[0]>=5]
 retard=sum(float(r['trip'])<.5 for r in court)
 txt(x,270,f'Ouverture • {refus}/32 départs refusés')
 txt(x,305,f'Court-circuit • {retard}/32 coupures après 5 ms')
 txt(x,340,f'Énergie maximale • {max(float(r["energie"]) for r in court)*1e6:.0f} µJ')
txt(34,377,'Panne simple d’un condensateur. Coupure et énergie évaluées sur la fuite de 100 Ω. Modèle LTspice.',15)
Path('comparaison.svg').write_text(''.join(svg)+'</g></svg>')
