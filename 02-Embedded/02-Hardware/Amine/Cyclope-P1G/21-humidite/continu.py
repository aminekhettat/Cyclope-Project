import csv,itertools
rows=[]
for tol,contact,v,ligne in itertools.product((.99,1.01),(.2,10,50,100,220,470,1000,10000),(2.66,2.94),(0,10)):
 rp=330*tol
 rs=68*(2-tol)
 i=v/(rp+rs+contact+ligne)
 rows.append(dict(tolerance=tol,contact=contact,rail=v,ligne=ligne,mA=round(1000*i,4),mW_rappel=round(1000*rp*i*i,4),ratio=round(1-rp*i/v,5),mAh_24h=round(24000*i,2)))
with open('continu.csv','w') as f:
 w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
for k in (.2,10,1000,10000):
 r=[x for x in rows if x['contact']==k]
 print(k,min(x['ratio'] for x in r),max(x['ratio'] for x in r),max(x['mW_rappel'] for x in r),max(x['mAh_24h'] for x in r))
