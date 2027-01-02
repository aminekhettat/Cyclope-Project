"""Conservation de charge dans un modèle de transfert à courant constant imposé."""
from generer import *
from math import expm1
tab=[]
for r in read('Mesures.csv'):
 if r['Source']!='retour' or r['Duree_us']!='100':continue
 vin=float(r['VINavant_V']);ci=float(r['C155_uF'])
 for co in [1.1,2.1,3.3]:
  for dt in [5,20,100]:
   # Temps en µs, capacités en µF, résistances en ohms et courants en A.
   ic=.1/(-10000*expm1(-dt/(10000*co)))
   for vmin in [1.45,2.0]:
    available=ci*(vin-vmin)-10e-6*dt
    assert available>0
    tab.append([ci,co,dt,vmin,1e3*ic,dt*ic,available,available-ic*dt])
assert len(tab)==36
save('Reserve','C155_uF Csortie_uF Duree_us VINmin_V Courant_mA Qrequise_uC Qdisponible_uC Solde_uC',tab)
