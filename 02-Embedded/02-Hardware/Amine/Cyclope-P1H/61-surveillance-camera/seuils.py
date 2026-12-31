"""Threshold window including separator tolerances and worst leakage, volts and ohms."""
import csv
with open('seuils.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('rail charge_min limite_service erreur_R Rhaut Rbas chute_min chute_max reprise_max Rhaut_min_admis Rhaut_max_admis intervalle_possible'.split())
 for label,low,limit,rt in [('DOVDD',2.709994,2.7,54900),('AVDD',2.699578,2.6,54900),('DVDD',1.453963,1.425,24300)]:
  for e in [0,.001,.01]:
   def thresh(v,sign):
    return v+rt*(1+sign*e)*(v/(10000*(1-sign*e))+sign*25e-9)
   def resistor(v,sign,u):
    return (u-v)/((1+sign*e)*(v/(10000*(1-sign*e))+sign*25e-9))
   mini=resistor(.396,-1,limit)
   maxi=resistor(.414,1,low)
   w.writerow([label,low,limit,e,rt,10000,*[round(x,6) for x in [thresh(.396,-1),thresh(.404,1),thresh(.414,1),mini,maxi]],int(mini<maxi)])
