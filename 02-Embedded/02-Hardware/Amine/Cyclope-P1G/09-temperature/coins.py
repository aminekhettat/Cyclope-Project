"""Contrôle analytique indépendant avec variations simultanées et offsets indépendants."""
from itertools import product
from math import log
import csv
lo=[1e6,-1e6];hi=lo.copy();nb=0;bad=0
for coef in product([.99,1.01],repeat=5):
 a,b,c,d,e=[r*k for r,k in zip([10000,10000,10000,5100,1000],coef)]
 for v,oh,oc,i,r,beta in product([2.47,2.53],[-.003,.003],[-.003,.003],[72e-6,78e-6],[9900,10100],[3380,3435,3950]):
  def t(seuil):return 1/(1/298.15+log(seuil/(r*i))/beta)-273.15
  froid=t(v*(b+c+d+e)/(a+b+c+d+e)+oc)
  chaud=t(v*(d+e)/(a+b+c+d+e)+oh)
  nb+=1
  bad+=not 0<=froid<=25<=chaud<=45
  for x,y in [(lo,froid),(hi,chaud)]:x[0]=min(x[0],y);x[1]=max(x[1],y)
with open('coins.csv','w') as f:
 w=csv.writer(f,delimiter=';')
 w.writerow(['cas','hors_plage_ou_25_exclu','froid_min','froid_max','chaud_min','chaud_max'])
 w.writerow([nb,bad,*lo,*hi])
assert not bad
