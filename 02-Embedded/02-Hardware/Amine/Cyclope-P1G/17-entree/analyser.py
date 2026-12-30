import sys,csv
sys.path.insert(0,'../05-verrou')
from resultats import lire
a=lire('insertion',216)+[dict(r,rev='3') for r in lire('reservoir17',72)]
def save(file,rows):
 with open(file+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
save('detail',a)
out=[]
for v in ['5.25','9','20']:
 for i in '0123':
  r=[x for x in a if x['vin']==v and x['rev']==i]
  assert len(r)==24
  def peak(k,f=1):return round(max(x[k]*f for x in r),3)
  out.append(dict(V=v,rev=i,Vmax=peak('crete'),Amax=peak('courant'),hausse=peak('montee'),baisse=peak('descente',-1),hors_pente=sum(x['montee']>100 or x['descente']< -10 for x in r),hors_23V=sum(x['crete']>23 for x in r),hors_28V=sum(x['crete']>=28 for x in r),uJ_R=peak('energie',1e6)))
save('bilan',out)
