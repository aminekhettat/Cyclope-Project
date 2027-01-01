"""Recherche de limites sans changement de schéma ni de consigne ALDO."""
from modele import *
from itertools import product
r=c.read(src/'Rappels-157-0.04.csv')
z={i['Port']:{j['Port']:float(i[j['Port']])/1000 for j in r} for i in r}
scale=1+.00393*(70-25)
rows=[]
for profile,tx,usb,cell,aux in product(('Fiche','Capture','Pointe'),(0,1),(0,.5),(.14,.40),(.006,.010,.018)):
 def calc(voc,loop,split='base',bus='Repos'):
  tirage={'R39':2.716/1485}
  if bus!='Repos':tirage.update(R24=2.716/1485,R25=2.716/1485)
  return c.sim(157,profile,tx,voc,cell,70,scale*loop,usb,split=split,rappels=tirage,ack=bus=='ACK',total=aux,reseau=z)
 # Borne à vide pour assurer SYS dans le modèle CC. Tous les cas de
 # répartition ont la même charge totale mais des masses locales différentes.
 def sysok(v):return min(calc(v,0,s,b)[3] for s,b in corners)>=3.2
 corners=list(product(('base',*c.logic),('Repos','Ecriture','ACK')))
 lo=3.0;hi=4.2
 assert sysok(hi)
 if sysok(lo):hi=lo
 else:
  for _ in range(13):
   mid=(lo+hi)/2
   if sysok(mid):hi=mid
   else:lo=mid
  assert sysok(hi) and not sysok(lo)
 # Ne pas confondre seuil SYS seul et fonctionnement autorisé de la cellule.
 for voc in (3.32,3.70,4.20):
  tests=[]
  for s,b in corners:
   u=calc(voc,0,s,b);v=calc(voc,.1,s,b)
   slopes=[(u[j]-v[j])*10 for j in (6,8,10)]
   assert all(x>0 for x in slopes)
   ceilings=[(u[j]-floor)/m for j,m,floor in zip((6,8,10),slopes,(2.705,2.60,1.425))]
   checks={'SYS':u[3]-3.2,'BAT':u[2]-3,'Entree_ALDO':u[5]-3.016,'Logique':u[7]-2.705,'WROOM':u[11]-3}
   tests.append((min(ceilings),s,b,checks,u,('IO','AV','DV')[ceilings.index(min(ceilings))]))
  limit,s,b,_,_,rail=min(tests,key=lambda x:x[0])
  failures=sorted({n for t in tests for n,x in t[3].items() if x<0})
  valid=limit>=0 and not failures
  if valid:
   for _,ss,bb,_,_,_ in tests:
    y=calc(voc,max(0,limit-1e-7),ss,bb)
    assert y[-1] and min(y[6],y[7])>=2.705-1e-9
   assert calc(voc,limit+1e-7,s,b)[dict(IO=6,AV=8,DV=10)[rail]]<dict(IO=2.705,AV=2.6,DV=1.425)[rail]
  rows.append([profile,tx,usb,cell,aux*1000,voc,hi,min(t[4][3] for t in tests),min(t[4][7] for t in tests),
    limit*1000,s,b,rail,','.join(failures),limit*1000 if valid else None,int(valid and limit>=.04),int(valid and limit>=.08)])
c.emit('Domaine','Profil TX USB_A Cellule_ohm Aux_mA Voc_V Voc_borne_SYS_V SYS_min_V Logique_min_V Limite_nappe_seule_mOhm Concentration Bus Rail Blocages_hors_nappe Limite_conjointe_mOhm Passe40 Passe80',rows)
print(len(rows),sum(x[-2] for x in rows),sum(x[-1] for x in rows))
