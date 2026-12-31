"""Critères proposés pour le placement. Budget de résistance hors contacts et vias."""
import csv
with open('pistes.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Fonction R_max_mohm I_mA chute_max_mV largeur_mm cuivre_um longueur_max_mm'.split())
 for label,r,i in [('DOVDD_aller',20,16),('AVDD_aller',20,35),('DVDD_aller',20,80),('DGND_retour',10,96),('AGND_retour',10,35)]:
  for width in (.13,.25,.4,.6):
   for t in (18,35):
    length=.001*r*width*(.001*t)/(1.724e-5*(1+.00393*50))
    w.writerow([label,r,i,r*i/1000,width,t,round(length,3)])
