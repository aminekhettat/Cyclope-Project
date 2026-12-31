from itertools import product
import csv
with open('marges.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['Haut_k','Bas_k','Source_V','Rsource_k','Fuite_uA_sortante','Tolérance','EN_V','Décision'])
 for (h,b),s,r,i,t in product([(160,137),(10,330),(10,100)],(0,0.4,1.8,3.06,3.3,4.2),(0.1,10,50,100,200),(-1,0,1),(-.01,.01)):
  u=h*(1+t)+r
  l=b*(1-t)
  v=(s/u-i/1000)/(1/u+1/l)
  w.writerow([h,b,s,r,i,t,round(v,5),'OK' if (v<.97 if s<1 else v>1.13) else 'Risque'])
