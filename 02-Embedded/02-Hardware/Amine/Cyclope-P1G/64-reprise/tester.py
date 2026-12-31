"""Captures artificielles en mémoire uniquement."""
from polarisation import analyser,champs
def essai(s=.75,ce=3,v=5,b=3.6,pas=.1,n=101,delta=.001):
 return analyser([dict(zip(champs,(i*pas,v,b,ce,s))) for i in range(n)],10000,10,1e7,1e5,delta)[0]
assert essai()=='compatible'
assert essai(0)=='hors plage'
assert essai(.720)=='indéterminé'
assert essai(.9)=='hors plage'
assert essai(delta=.05)=='indéterminé'
for args in (dict(ce=1.4),dict(v=4.2),dict(n=100),dict(pas=.11),dict(pas=0),dict(s=float('nan')),dict(delta=-.1)):
 try:essai(**args)
 except ValueError:continue
 raise AssertionError(args)
print('12 contrôles synthétiques du lecteur IN12 réussis. Aucune acquisition physique.')
