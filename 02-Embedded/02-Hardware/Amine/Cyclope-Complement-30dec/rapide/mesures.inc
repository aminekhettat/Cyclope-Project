Vsense out rail 0
Xmodules rail 0 modules
.tran 0 2.4m 0 100n
.save V(vin) V(out) V(bat) V(sys) I(Vcell) I(Vsense)
.meas tran rx AVG I(Vsense) FROM 1.32m TO 1.39m
.meas tran tx AVG I(Vsense) FROM 1.5m TO 1.59m
.meas tran pic AVG I(Vsense) FROM 1.91m TO 1.99m
.meas tran creux MIN V(out) FROM 1.4m TO 2.4m
.meas tran haut MAX V(out) FROM 1.4m TO 2.4m
.meas tran entree MIN V(vin) FROM 1.8m TO 2m
.meas tran cellule AVG -I(Vcell) FROM 1.93m TO 1.99m
