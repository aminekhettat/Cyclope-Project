from itertools import product
import csv
rows=[]
for nom,cs,cl in [('H27',.33,4.7),('T1',2.2,4.7),('T2',3.3,4.7),('T3',3.3,10)]:
 g=[]
 for ks,kl,es,el,parS,parL in product((.95,1.05),(.95,1.05),(.8,1.2),(.8,1.2),(0,.05),(0,.05)):
  sp=.422*(ks*cs+parS)*es
  lp=.422*(kl*cl+parL)*el
  g.append([nom,cs,cl,ks,kl,es,el,parS,parL,sp,lp,lp-sp])
 print(nom,*[round(f(r[i] for r in g),6) for i in [9,10,11] for f in (min,max)],'tLP<=tSP',sum(r[-1]<=0 for r in g))
 rows+=g
with open('temps.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('profil Cs_nF Cl_nF tolS tolL errS errL parasiteS_nF parasiteL_nF tSP_s tLP_s préavis_s'.split())
 w.writerows(rows)
