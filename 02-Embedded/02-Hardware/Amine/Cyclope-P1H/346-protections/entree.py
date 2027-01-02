"""Contrôle stationnaire des seuils du TPS259474L. Aucun écrêtage dynamique présumé."""
import csv,itertools,math
from pathlib import Path
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(r)
with open('../338-ensemble/BOM.csv') as f:p={r['Repere']:r['Valeur'] for r in csv.DictReader(f,delimiter=';')}
assert [p[r] for r in ('R17','R18','R4','R16','C37','C4','R3')]==['34k8 0.1%','10k 0.1%','24k9 0.1%','10k 0.1%','3n3 C0G','10u','2k55 1%']
out=[]
for rail,upper in [('UV',24900),('OV',34800)]:
 for edge,values in [('montee',(1.183,1.223)),('descente',(1.076,1.116))]:
  for tol in (.001,.003,.0035,.004,.005):
   for a,b,il,v in itertools.product((-1,1),(-1,1),(-1e-7,1e-7),values):
    r1=upper*(1+a*tol);r2=10000*(1+b*tol)
    src=v*(1+r1/r2)+r1*il
    assert abs((src-v)/r1-v/r2-il)<1e-15
    out.append([rail,edge,tol,r1,r2,il*1e6,v,src])
   vals=[r[-1] for r in out[-16:]]
   print(rail,edge,tol,min(vals),max(vals),flush=True)
assert len(out)==320
save('Seuils','Entree Sens Tolerance Rhaut_ohm Rbas_ohm Fuite_uA Seuil_V Source_V',out)
rows=[]
for c37,c4 in itertools.product((3135,3300,3465),(5,10,12)):
 sr=2000/c37;duration=5/sr;i=c4*sr
 assert abs(duration*i-5*c4)<1e-10
 rows.append([c37,c4,sr,duration,i,5*c4])
save('Rampe','C37_pF C4_uF Pente_V_ms Duree_5V_ms Appel_C4_mA Charge_uC',rows)
with open('../79-vbus/protections.csv') as f:tests=[t for t in csv.DictReader(f,delimiter=';') if t['pick']=='0']
assert len(tests)==8
errors=[]
for t in tests:
 for col,net,front in [('uon','UV','montee'),('uoff','UV','descente'),('ooff','OV','montee'),('orearm','OV','descente')]:
  vals=[d[-1] for d in out if d[:3]==[net,front,float(t['spread'])]]
  ref=min(vals) if int(t['edge'])==-1 else max(vals)
  errors.append(abs(ref-float(t[col])))
print('Ecart maximal H79 en V',max(errors))
assert len(errors)==32 and max(errors)<1e-5
