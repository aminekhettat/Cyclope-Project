from reception import *
with open('mesures.csv') as file:
 rows=list(csv.DictReader(file,delimiter=';'))
def refuse(data):
 try:list(analyse(data))
 except ValueError:return
 raise AssertionError('acceptation indue')
refuse(rows)
for q in rows:q.update(zip(fields[3:],'.1 3 .2 2.6 .01 0 100 0'.split()))
assert all(x[-1]=='présélection' for x in analyse(rows))
refuse(rows[:-1]);refuse(rows+[rows[0]])
for key,value in [('registre','FF'),('Vmin','nan'),('Vmax','inf'),('incertitude_V','0'),('trames','0'),('erreurs','101'),('voie','XCLK')]:
 refuse([dict(rows[0],**{key:value})]+rows[1:])
for key,value in [('Vmin','.055'),('Vmax','5.445'),('VOL','.505'),('VOH','1.975'),('parasites','1'),('erreurs','1')]:
 assert [x[-1] for x in analyse([dict(rows[0],**{key:value})]+rows[1:])].count('revoir')==1
print('Jeux synthétiques uniquement, 44 lignes, 10 refus et 6 écarts détectés')
