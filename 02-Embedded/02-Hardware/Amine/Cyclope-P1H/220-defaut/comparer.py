import csv
def lire(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
rows=[]
for a,b in zip(lire('../194-reservoir/Module.csv'),lire('Module.csv'),strict=True):
 k=list(a.values())[:6];assert k==list(b.values())[:6]
 x,y=float(a['Pic_V']),float(b['Pic_V'])
 dt=None
 if a['t1575_us'] and b['t1575_us']:dt=1000*(float(b['t1575_us'])-float(a['t1575_us']))
 rows.append([*k,x,y,1000*(y-x),dt,int(x<=1.575<y),int(y<=1.575<x)])
assert len(rows)==324
with open('Defaut.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Vin_V DV0_V C155_uF Cmodule_uF R_ohm Charge_mA Pic18_V Pic35_V Delta_mV Delta_t_ns Nouveau Supprime'.split());w.writerows(rows)
print('Delta max mV',max(r[8] for r in rows),'avance max ns',-min(r[9] for r in rows if r[9] is not None))
for r in rows:
 if any(r[-2:]):print(r)
