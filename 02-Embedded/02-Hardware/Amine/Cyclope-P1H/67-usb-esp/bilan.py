"""Contrôle indépendant en circuit RC sans charge, hors dynamique du superviseur."""
import csv, math
with open('partageRC.csv') as f:
 rows=list(csv.DictReader(f,delimiter=';'))
out=[]
for x in rows:
 if float(x['load']):continue
 t=float(x['tol'])
 a=4980*(1+.00325*t)+43*(1+.02*t)
 b=499*(1-.00325*t)
 r=1/(1/(a+b)+1/34900+1/44800)
 vin=float(x['vin'])
 leak=25e-9*t
 end=-leak*b*r/(a+b)
 limit=.95*.405*(1+.02*t)*(1+a/b)+leak*a
 cap=2.98e-3/(r*math.log((vin-end)/(limit-end)))-264e-9
 y=end+(vin-end)*math.exp(-3e-3/(r*(264e-9+float(x['downstream']))))
 err=1000*(y-float(x['v3']))
 assert abs(err)<1 and (float(x['downstream'])<=cap)==(x['sous_seuil']=='True')
 out.append([x['supply'],x['tol'],x['downstream'],round(cap*1e6,4),round(y,6),round(err,4)])
assert len(out)==12
with open('bilan.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['Source_V','Coin','Aval_F','Limite_aval_uF','V3_calc_V','Écart_LT_mV'])
 w.writerows(out)
print(min(x[3] for x in out),max(abs(x[5]) for x in out))
