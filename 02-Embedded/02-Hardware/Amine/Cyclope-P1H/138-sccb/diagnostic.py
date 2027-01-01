"""Convertir les paires ouvertes du DRC en extrémités de recherche sur grille de 50 µm."""
import csv,re
def point(t):
 x,y=map(float,re.search(r'@\(([0-9.]+) mm, ([0-9.]+) mm',t).groups())
 return [round(20*(x-76.5)),round(20*(y-63)),2 if 'In2.Cu' in t else int('on B.Cu' in t)]
for n,p,q in list(csv.reader(open('Ouverts.csv'),delimiter=';'))[1:]:
 print(n,*point(p),*point(q))
