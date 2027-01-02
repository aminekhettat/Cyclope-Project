import math,csv
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def measure(name):
 groups={}
 for r in read('Chemins'+name):
  key=(r['Composant'],r['Boucle'],r['Sens'])
  coords=groups.setdefault(key,[])
  assert int(r['Ordre'])==len(coords)
  coords.append((float(r['X_mm']),float(r['Y_mm']),[0,.13,.87,1][int(r['Couche'])]))
 assert len(groups)==26
 def length(a):return sum(math.dist(x,y) for x,y in zip(a,a[1:]))
 def front(a):
  # Jusqu’au premier changement de couche, sans crédit d’un raccourci hors cuivre.
  k=next((i for i in range(1,len(a)) if a[i][2]!=a[0][2]),len(a))
  return length(a[:k])
 return {(c,r):[length(g),length(groups[c,r,'retour']),front(groups[c,r,'retour'])] for (c,r,s),g in groups.items() if s=='aller'}
a,b=map(measure,['H227','H333'])
assert a.keys()==b.keys()
with open('Protections.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['Diode','Contact']+[x+'_'+y+'_mm' for x in ('Aller','Retour','Retour_face') for y in ('H227','H333','Delta')])
 for key in sorted(a):w.writerow([*key,*[round(n,5) for i,j in zip(a[key],b[key]) for n in (i,j,j-i)]])
