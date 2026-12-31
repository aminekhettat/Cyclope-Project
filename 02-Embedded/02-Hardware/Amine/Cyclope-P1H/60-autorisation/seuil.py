"""Fenêtre admissible pour une alerte en amont de la limite DOVDD H49."""
import csv,itertools
vin=3.094
r=.175+.25*(1+.00393*45)
with open('fenetre.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('reglage_V min_charge_V max_vide_V pente_V_ms delai_us tolerance_pct seuil_min_V seuil_max_V faisable'.split())
 for v,s,t,e in itertools.product([2.8,2.9],[0,1,14,280],[.1,1,5],[.001,.005,.01]):
  low=min(.97*v,vin-.3)-r*.0128
  high=1.03*v
  alarm=(2.7+s*t/1000)/(1-e)
  upper=low/(1+e)
  w.writerow([v,round(low,6),round(high,6),s,t,e*100,round(alarm,6),round(upper,6),int(alarm<upper and high<=3)])
