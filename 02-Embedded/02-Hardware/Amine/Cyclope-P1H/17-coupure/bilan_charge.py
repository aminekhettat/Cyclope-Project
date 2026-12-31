"""Borne capacitive idéale, détection après passage à 3,15 V."""
import csv
with open('reserve.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['V_initial_V','I_ESP_A','detection_us','delestage_us','charge_uC','C_min_uF'])
 for v in (3.15,3.094,3.05):
  for i in (.2,.5):
   for t in (1,5,20):
    for tau in (2,50):
     q=(i+.1225)*t+i*tau+.001*(50-tau)
     w.writerow([v,i,t,tau,round(q,4),round(q/(v-3),2)])
