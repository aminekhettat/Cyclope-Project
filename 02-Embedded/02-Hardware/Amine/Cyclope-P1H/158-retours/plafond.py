"""Recherche par dichotomie du courant local admissible en capture."""
from charges import *
from itertools import product
def get(r,h):
 a=read(f'Rappels-{r}-{h}.csv')
 return {i['Port']:{j['Port']:float(i[j['Port']])/1000 for j in a} for i in a}
out=[]
for rev in (156,157):
 z=get(rev,'0.04');z0=get(rev,'0.08')
 for key in z:
  assert abs(z0[key][key]/z[key][key]-1)<.01
 for profil,etat,port,guard in product(('Fiche','Capture','Pointe'),('Repos_bus','Ecriture','Acquittement'),(0,.5),(0,5)):
  tirage={'R39':2.716/1485}
  if etat!='Repos_bus':tirage.update(R24=2.716/1485,R25=2.716/1485)
  pull=sum(tirage.values())
  def test(total):
   y=sim(rev,profil,0,3.32,.14,70,.094148,port,rappels=tirage,ack=etat=='Acquittement',total=total,reseau=z)
   return (min(y[6],y[7])-2.7)*1000-guard,y
  lo=pull;hi=.1
  initial,best=test(lo)
  assert test(hi)[0]<0
  if initial>=0:
   for _ in range(18):
    mid=(lo+hi)/2
    m,y=test(mid)
    if m>=0:lo=mid;best=y
    else:hi=mid
   assert test(lo)[0]>=0>test(hi)[0]
  base,v=test(.04 if profil=='Pointe' else .018)
  out.append([rev,profil,etat,port,guard,pull*1000,initial,1000*lo if initial>=0 else None,
              1000*(lo-pull) if initial>=0 else None,base,v[3],v[10],int(initial>=0 and best[3]>=3.2 and best[10]>=1.425)])
emit('Plafonds','Rev Profil Bus Port_A Garde_mV Tirages_mA Reserve_sans_logique_mV Total_max_mA Logique_max_mA Marge_profil_mV SYS_profil_V DV_profil_V Seuils_SYS_DV_au_max',out)
