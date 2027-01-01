"""Rejeu au même pas et aux mêmes bornes que la référence H155."""
from geometrie import *
net=sys.argv[1]
with open('../156-distribution/Convergence.csv') as f:
 h,={float(i['Pas_mm']) for i in csv.DictReader(f,delimiter=';') if i['Reseau']==net}
b=load(Path('../164-diodes/Renfort'))
init()
try:rows=list(analyse(b,net,cases[net],h))
finally:g.finalize()
with open(net+'.csv','x') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Reseau Trajet Source Charge Pas_mm Noeuds R_mOhm F_mW In1_mW In2_mW B_mW Trous_mW I_trou_max_A Residu_A Ilots'.split())
 w.writerows(rows)
print(net,h,len(rows))
