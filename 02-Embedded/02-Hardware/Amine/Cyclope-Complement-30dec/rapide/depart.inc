* Cellule 1S, polarisation, BATFET actif et auxiliaires
Vcell oc 0 PWL(0 0 50u {eoc})
Rcell oc pol {ri}
Rpol pol bat 40m
Cpol pol bat 250m
Raxp bat sys {rfet}
Baux sys 0 I=.12*limit(V(sys)-1,0,1)/max(V(sys),1)
Csys sys 0 {cs} Rser=8m
Ddep 0 depart esd
.model esd D(Bv=6.4 Ibv=1m Rs=.9 Cjo=152p)
* Contact + cuivre aller retour en serie
Vsonde depart fil 0
Rligne fil bout {rl}
Lligne bout vin {ll}
Darr 0 vin esd
Cin vin 0 {ci} Rser=6m
Chf vin 0 100n Rser=20m
Cout out 0 {co} Rser=12m
Cdec out 0 100n Rser=20m
