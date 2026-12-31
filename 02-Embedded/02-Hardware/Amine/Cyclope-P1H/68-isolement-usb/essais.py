from traces import verifier
import csv
def mesure(edge):
 return [dict(t_s=i*1e-6,contact=int(i<0),TP10=5 if i<0 else 0,TP11=5,TP31=3.3 if i<edge else .1,V33=3.3) for i in range(-150,5101)]
for edge,result in [(2000,'PASSE'),(2996,'PASSE'),(2998,'ECHEC'),(6000,'ECHEC')]:
 assert verifier(mesure(edge),.01,1e-6)[0]==result
for field,value in [('TP31',3.3),('TP31',.82)]:
 rows=mesure(1500)
 rows[4150][field]=value
 assert verifier(rows,.01,1e-6)[0]=='ECHEC'
for i,k,v in [(3,'TP31',0),(50,'TP10',4),(450,'TP11',float('nan')),(250,'contact',1),(3,'t_s',1),(500,'V33',2.4)]:
 rows=mesure(1500)
 rows[i][k]=v
 try:verifier(rows,.01,1e-6)
 except ValueError:continue
 raise AssertionError(k)
print('12 essais synthétiques, aucune mesure physique')
def lire(name):
 with open(name+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
mapping={x['Repère imprimé']:x['Code'] for x in lire('reperes')}
assert len(mapping)==len(lire('reperes'))==153
bom={x['Repère']:x['LCSC'] for x in lire('nomenclature')}
assert len(bom)==len(lire('nomenclature'))==7 and all(mapping[k]==v for k,v in bom.items())
assert set(bom)=={x['Repère'] for x in lire('serigraphie')}
print('7 repères de la feuille concordent avec la projection de 153 repères')
