import csv,itertools,math
from decimal import Decimal
def read(p):
 with open('../54-configurations/'+p,encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={r['code']:r for r in read('catalogue.csv')}
base={r['Repère']:r['Code'] for r in read('projection.csv')}
assert base['U81']=='C7272' and base['R11']=='C423231'
with open('budget.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['Hypothèse','Positions montées','Codes','USD min','USD max'])
 for label in ('H54','Transfert U81','Superviseur supplémentaire'):
  data=base.copy()
  if label!='H54':
   del data['R11']
   data.update(R14='C25741',C12='C1525')
  if label=='Superviseur supplémentaire':
   data.update(U221='C7272',C221='C1525')
  w.writerow([label,len(data),len(set(data.values())),*[sum(Decimal(codes[c][k]) for c in data.values()) for k in ('min_USD','max_USD')]])
with open('decharge.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('C_uF R_ohm V_initiale V_4ms V_8ms Temps_3V_ms Temps_075V_ms'.split())
 for c,r,v in itertools.product((10,16,22),(1000,100000),(3.215,3.365)):
  tau=c*1e-3/(1/r+1/329900)
  w.writerow([c,r,v,*[round(v*math.exp(-t/tau),5) for t in (4,8)],*[round(tau*math.log(v/u),5) for u in (3,.75)]])
