import csv
with open('jeux.csv') as f:
 rows=list(csv.reader(f,delimiter=';'))[1:]
assert len(rows)==720
assert all(abs(float(g)-float(r)-.5)<1e-5 for _,_,g,r in rows)
for cas,mini in [('H77 fermé',-.2),('H77 course',-.1),('Tirette course',.3),('Tirette doigt',-.4),('Ruban rangé',.25),('Prise haute',2.2)]:
 assert min(float(r) for n,_,_,r in rows if n==cas)==mini
with open('../78-autonomie/contrat_parois.csv') as f:
 total=sum(float(x[1]) for x in list(csv.reader(f,delimiter=';'))[1:])
assert round(total,3)==49.401
print(len(rows),round(total+.1+.02,3))
