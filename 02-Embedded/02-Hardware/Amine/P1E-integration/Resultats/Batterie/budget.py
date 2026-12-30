import csv
with open('courant.csv','w') as f:
 w=csv.writer(f,delimiter=';')
 w.writerow(['ESP mA','Camera mA','Coeur via AXP mA','Sortie avec LED mA','Batterie A a VIN 2.3 V','L1 crete A','Isat avec marge A'])
 for cpu,cam,core in [(355,98,64),(355,98,0),(500,150,96),(500,150,0),(760,150,0)]:
  ma=cpu+cam+2-core
  vin=2.3; vo=3.30769; d=1-vin/vo; eta=.85
  ib=ma/1000/eta/(1-d)
  il=ib+vin*d/(2*1.4*.376)
  w.writerow([cpu,cam,core,ma,round(ib+.03+core/1000,3),round(il,3),round(il*1.2,3)])
