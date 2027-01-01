import csv,math,sys
def lire(r,s):
 with open(f'Cas-{r}-{s}.csv') as f:return float(next(csv.DictReader(f,delimiter=';'))['Minimum_uV'])
def seuil(r):
 a,b=lire(r,120),lire(r,175)
 assert a>b
 return 120+a*55/(a-b)
if sys.argv[1]=='plan':
 for r in (10,20,30):
  n=math.floor(seuil(r))
  assert 50<n<200
  for s in (n,n+1):print(r,s)
else:
 with open('Limites.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Retour_mOhm Garde120_uV Garde175_uV Estimation_mOhm Bas_mOhm Garde_bas_uV Haut_mOhm Garde_haut_uV'.split())
  for r in (10,20,30):
   x=seuil(r);s=math.floor(x)
   line=[r,lire(r,120),lire(r,175),x,s,lire(r,s),s+1,lire(r,s+1)]
   print(line);assert line[5]>=0>line[7];w.writerow(line)
