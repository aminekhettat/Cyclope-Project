import itertools,csv
with open('Bobine.csv','w',encoding='utf-8-sig') as f:
 w=csv.writer(f,delimiter=';')
 w.writerow('Vin_V Iout_A rendement f_MHz L_nH Ipic_A Isat_cible_A'.split())
 for v,i,e,freq,l in itertools.product([1.9,2.1,2.3],[.858,1.03],[.8,.85],[1.68,2.1],[376,470]):
  d=1-v/3.31
  p=i/(e*(1-d))+v*d/(2*freq*1e6*l*1e-9)
  w.writerow([v,i,e,freq,l,p,p*1.2])
  if e==.8 and freq==1.68 and l==376:print(v,i,round(p*1.2,3))
