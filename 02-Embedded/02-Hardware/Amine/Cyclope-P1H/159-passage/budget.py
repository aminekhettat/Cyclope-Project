"""Plafond conjoint de résistance AL1 et U151, à charges imposées."""
from modele import *
from itertools import product
r=c.read(src/'Rappels-157-0.04.csv')
z={i['Port']:{j['Port']:float(i[j['Port']])/1000 for j in r} for i in r}
al=c.new['AL1','io']*1.1965
rows=[]
for profil,port,loop,ack,aux in product(('Fiche','Capture','Pointe'),(0,.5),(.04,.08,.25),(False,True),(.006,.010,.018)):
 io={'Fiche':.006,'Capture':.0128,'Pointe':.060}[profil]
 tirage={'R39':2.716/1485}
 if ack:tirage.update(R24=2.716/1485,R25=2.716/1485)
 assert sum(tirage.values())<=aux
 y=c.sim(157,profil,0,3.32,.14,70,loop*1.1768,port,rappels=tirage,ack=ack,total=aux,reseau=z)
 i=io+aux
 m=min(y[6],y[7])-2.705
 plafond=.175+al+m/i
 assert abs(m-(plafond-.175-al)*i)<1e-10
 rows.append([profil,port,loop*1000,int(ack),aux*1000,(aux-sum(tirage.values()))*1000,y[3],y[5],y[6],y[7],
  m*1000,plafond*1000,(plafond-al)*1000,(plafond-.175)*1000/1.1965,int(y[-1] and m>=0)])
c.emit('Budget','Profil USB_A Boucle25_mOhm ACK Aux_total_mA Logique_hors_rappels_mA SYS_V Entree_ALDO_V Module_V Local_V Marge_5mV_mV Serie_max_70_mOhm U151_max_mOhm AL1_max_20_mOhm Filtre_avec_garde',rows)
print('AL1 à chaud',al,'cas',len(rows),'acceptés',sum(r[-1] for r in rows))
