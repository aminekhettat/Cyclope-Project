"""Limite du levier AL1 seul, pire des 18 répartitions par cas."""
from modele import *
from itertools import product
r=c.read(ref/'161-DOVDD-0.04.csv')
z={i['Port']:{j['Port']:float(i[j['Port']])/1000 for j in r} for i in r}
scale=1+.00393*(70-25)
k=1+.00393*(70-20)
r0=c.new['AL1','io']
rows=[]
for i in c.read('Domaine.csv'):
 profile=i['Profil']
 aux=float(i['Aux_mA'])/1000
 current=aux+{'Fiche':.006,'Capture':.0128,'Pointe':.060}[profile]
 for loop in (.04,.08):
  checks=[]
  for s,b in product(('base',*c.logic),('Repos','Ecriture','ACK')):
   pull={'R39':2.716/1485}
   if b!='Repos':pull.update(R24=2.716/1485,R25=2.716/1485)
   def calc(resistance):
    c.new['AL1','io']=resistance
    try:return c.sim(157,profile,int(i['TX']),float(i['Voc_V']),float(i['Cellule_ohm']),70,scale*loop,float(i['USB_A']),split=s,rappels=pull,ack=b=='ACK',total=aux,reseau=z)
    finally:c.new['AL1','io']=r0
   u=calc(r0)
   floor=2.705
   margin=min(u[6],u[7])-floor
   ceiling=r0+margin/(k*current)
   if ceiling>=0:
    t=calc(ceiling)
    assert abs(min(t[6],t[7])-floor)<1e-8
   checks.append((ceiling,s,b,'module' if u[6]<u[7] else 'logique',margin,
       min(u[3]-3.2,u[2]-3,u[5]-3.016,u[8]-2.6,u[10]-1.425,u[11]-3)))
  r,s,b,p,margin,_=min(checks)
  other=min(t[-1] for t in checks)
  assert (r>=r0 and other>=0)==bool(int(i['Passe'+str(int(loop*1000))]))
  rows.append([*list(i.values())[:6],loop*1000,s,b,p,margin*1000,r*1000,other*1000,
    int(other>=0 and r>=0),int(other>=0 and r>=r0),int(other>=0 and r>=r0/.8)])
assert len(rows)==432
c.emit('Budget','Profil TX USB_A Cellule_ohm Aux_mA Voc_V FPC_mOhm Concentration Bus Point Garde_restante_mV AL1_max_20C_mOhm Marge_autres_mV Passe_AL1_ideal Passe_actuel Passe_section_AL1_80pct',rows)
for f in (40,80):
 for profile in ('Fiche','Capture','Pointe'):
  selected=[x for x in rows if x[6]==f and x[0]==profile]
  print(f,profile,len(selected),*[sum(x[j] for x in selected) for j in (-3,-2,-1)])
