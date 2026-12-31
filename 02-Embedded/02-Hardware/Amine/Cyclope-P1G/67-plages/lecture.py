"""Carte pédagogique des défauts stables. Lecture directe des sorties LTspice."""
import csv
rows=list(csv.DictReader(open('pont.csv'),delimiter=';'))
rs=sorted({int(x['rp']) for x in rows})
with open('pont.svg','w') as f:
 def w(s):print(s,file=f)
 def txt(x,y,s,c='#162d4d',h=15,a='start'):
  w(f'<text x="{x}" y="{y}" text-anchor="{a}" fill="{c}" font-size="{h}">{s}</text>')
 w('<svg xmlns="http://www.w3.org/2000/svg" width="962" height="415" viewBox="0 0 962 415" font-family="sans-serif"><rect width="100%" height="100%" fill="#f3f6fa"/>')
 txt(24,36,'Détection d’un pont entre les fils de mesure',h=24)
 txt(24,64,'Tension AON de 2,7 V   •   Valeurs nominales   •   Chaud simulé par 5 kΩ   •   Témoin à 1 TΩ')
 txt(24,110,'Résistance du pont',h=14)
 for j,r in enumerate(rs):
  x=202+j*62
  lab=str(r//1000).replace('1000','1 M')+' k' if 1000<=r<1000000 else {1:'1 Ω',1000000:'1 M',10**12:'Témoin'}[r]
  if r in (2200,4700):lab='2,2 k' if r==2200 else '4,7 k'
  if r not in [1,10**12]:lab+='Ω'
  txt(x+29,109,lab,h=12,a='middle')
  for i,s in enumerate(['Deux sondes à 25 °C','Face A chaude','Face B chaude','Fil A ouvert','Fil B ouvert']):
   y=125+i*44
   val=next(float(b['alarme']) for b in rows if int(b['rp'])==r and int(b['incident'])==i and b['vf']=='2.7')
   if not j:txt(24,y+24,s,h=15)
   fail=(not val and i!=0)
   color='#b33725' if fail else '#13706b' if val else '#d8e2ed'
   w(f'<rect x="{x}" y="{y}" width="58" height="39" rx="4" fill="{color}"/>')
   txt(x+29,y+24,'Raté' if fail else 'Arrêt' if val else 'Libre','#ffffff' if val or fail else '#19334b',13,'middle')
 txt(24,378,'Arrêt = alarme du comparateur. Libre = aucune alarme à température normale. Raté = danger sans alarme.',h=14)
 txt(24,400,'Un état libre à 25 °C ne prouve pas l’absence de pont. Données extraites de pont.csv.',h=14)
 w('</svg>')
