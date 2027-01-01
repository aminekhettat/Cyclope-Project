from reception import *
import random,tempfile
rng=random.Random(177)
entete='J2 R_mOhm Erreur_max_mOhm'
def test():
 for cas,rm,err in [('A',15,0),('B',15,1),('C',25,2),('D',50,5)]:
  f=f'Temoin{cas}.csv'
  write(f,entete,[(j,rm,err) for j in pins])
  report(lire(f),f'Garde{cas}.csv')
 with tempfile.TemporaryDirectory() as tmp:
  p=Path(tmp)/'erreur.csv'
  base=[[i,10,1] for i in pins]
  for mauvais in [base[:4],base+[base[0]],base[:4]+[base[0]],*([*base[:4],[23,x,u]] for x,u in [(-1,1),(10,-1),(10,'nan'),('inf',2),('',1)])]:
   write(p,entete,mauvais)
   try:lire(p)
   except ValueError:continue
   raise AssertionError(mauvais)
 nb=0
 for _ in range(5):
  bounds=[(rng.uniform(1,20),rng.uniform(25,150)) for p in pins]
  for res in control(bounds):
   label=tuple(res[:6])
   for v in product(*bounds,(0,math.inf)):
    y=calc(label,*v)
    assert all(y[i]>=res[6+5*i]-1e-10 for i in range(3))
    nb+=1
   for _ in range(20):
    y=calc(label,*[rng.uniform(*t) for t in bounds],10**rng.uniform(-4,6))
    assert all(y[i]>=res[6+5*i]-1e-10 for i in range(3))
    nb+=1
 print(nb,'points, trois rails')
test()
