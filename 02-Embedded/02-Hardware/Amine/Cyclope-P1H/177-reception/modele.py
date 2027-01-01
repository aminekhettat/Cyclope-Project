"""Chute sur cinq conducteurs et transfert entre masses, charges figées de H174."""
from pathlib import Path
import math,csv
from itertools import product
from functools import lru_cache

def read(path):
 with open(path) as f:return list(csv.DictReader(f,delimiter=';'))
def write(path,h,rows):
 with open(path,'w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(rows)

source=Path('../174-horloge')
grid=read(source/'Grille.csv')
names=('XCLK','PCLK','Activite','Charge_pF','TX','Bus')
def key(r):return tuple(r[n] for n in names)
cases={key(r):r for r in grid}
assert len(cases)==144
ports=read(source/'174-GND-0.14.csv')
# Tous les termes z sont en mΩ à chaud, les courants en A, les résultats en mV.
z={r['Port']:{t['Port']:1.1965*float(r[t['Port']]) for t in ports} for r in ports}
def d(p):return z[p]['io']-z[p]['analogique']
def voltage(p,gc):return sum(z[p][j]*i for j,i in gc.items())
@lru_cache(None)
def charges(label):
 r=cases[label]
 act=float(r['Activite']);p=float(r['PCLK'])
 f={'U95':4*act*p,'U96':4*act*p,'U97':(1+2*act)*p}
 courant={u:(2*2.8+23*3.3)*v*1e-6 for u,v in f.items()}
 ack=2.716/1485 if r['Bus']=='ACK' else 0
 local=(1 if r['Bus']=='Repos' else 3)*2.716/1485-ack
 courant.update(pack=float(r['Ib_A']),buck=float(r['Buck_A'])-sum(f.values())*23*3.3e-6+local,
    radio=(.355 if r['TX']=='1' else .095)+local,io=.0128+ack,coeur=.080,analogique=.035,
    R95=1.4/990,U161=float(r['Porte_mA'])/1000)
 return courant,voltage('io',courant)-voltage('analogique',courant)
def calc(label,r10,r14,r15,r21,r23,lien):
 r=cases[label]
 gc,ecart=charges(label)
 id0=gc['io']+gc['coeur']
 ia0=gc['analogique']
 # Deux nœuds de retour. Courant positif de la masse numérique vers l'analogique.
 courant=(ecart+id0*r10-ia0*r23)/(r10+r23+lien+d('io')-d('analogique'))
 i10=id0-courant;i23=ia0+courant
 io=1000*float(r['IO0_V'])-.0128*r14-i10*r10+courant*d('io')
 av=1000*float(r['AV0_V'])-.035*r21-i23*r23+courant*d('analogique')
 # Sortie asservie à la masse locale de U153, pas à celle du convertisseur U3.
 assert 1000*float(r['VinLDO_V'])+courant*d('ldo')>1970
 dv=1000*float(r['DV0_V'])-.080*r15-i10*r10+courant*(d('coeur')-d('ldo'))
 return io,dv,av,i10,i23,courant
