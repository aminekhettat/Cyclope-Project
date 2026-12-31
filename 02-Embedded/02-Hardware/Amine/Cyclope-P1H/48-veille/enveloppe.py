"""Calcul de contrôle indépendant du modèle par points de railsH48, inclut SYS maintenu par USB."""
import csv,itertools
with open('enveloppe.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('source tj_C V_aldo_in R_ligne_ohm IO_min AV_min coeur_AXP_min coeur_LDO_min IO_mW AV_mW coeur_interrupteur_mW statut'.split())
 for label,vin in [('USB_SYS_hypothese',4.4),('USB_SYS_haut',4.8),('V33_creux',3.094),('SYS_creux_H36',2.671),('V33_bas',3.2143),('V33_haut',3.3981)]:
  for t in range(-20,71):
   r=.25*(1+.00393*(t-25))
   io=min(2.716,vin-.3)-(.175+r)*.0128
   av=min(2.716,vin-.3)-(.175+r)*.035
   dv=min(1.455,vin-.3)-(.265+r)*.08
   ld=1.4775-r*.08
   w.writerow([label,t,vin,round(r,6),*[round(v,6) for v in [io,av,dv,ld,1000*.175*.0128**2,1000*.175*.035**2,1000*.265*.08**2]],'compatible_hybride_DC' if io>=2.7 and av>=2.6 and ld>=1.425 else 'refus'])
print('Puissances des interrupteurs en mW',*[1000*r*i*i for r,i in [(.175,.0128),(.175,.035),(.265,.08)]])
print('R maximale du chemin DVDD en ohm, puis interrupteur à 70 °C',.030/.080,.030/.080-.25*(1+.00393*45))
print('Débit maximum AXP pour 100 uA dans le modèle de veille aux deux extrêmes',100-45.3964,100-66.4822)
