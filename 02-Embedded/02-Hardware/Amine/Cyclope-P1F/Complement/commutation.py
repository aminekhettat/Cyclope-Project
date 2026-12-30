from lecture import read
from pathlib import Path
import csv,re
x=read('Charge.raw')
t=x['time']
v=x['V(out)']
print('fin',t[-1],v[-1])
if t[-1]<1199.99:raise SystemExit(1)
log=Path('Charge.log').read_text()
assert 'Total elapsed time:' in log
def interval(k,start,end):
 return [y for a,y in zip(t,x[k]) if start<=a<=end]
s={'Vin_min_V':min(interval('V(vin)',530,610)),'Vout_min_V':min(interval('V(out)',490,610)),'Vout_max_V':max(v),'I_L_max_A':max(x['I(L1)']),'PG_min_V':min(interval('V(pg)',490,610)),'EN_off_max_V':max(interval('V(en)',612,1200)),'Vfinal_V':v[-1],'delai_04_us':max(a for a,y in zip(t,v) if y>.4)-610}
print(s)
assert s['EN_off_max_V']<.4 and s['Vfinal_V']<.4
for a,k in [('dem','Vout_max_V'),('creux','Vout_min_V'),('bobine','I_L_max_A')]:
 y=float(re.search('^'+a+': .*?=([0-9.]+)',log,re.M)[1])
 assert abs(y-s[k])<.01
with open('Charge.csv','w',encoding='utf-8-sig') as f:
 w=csv.writer(f,delimiter=';')
 w.writerow(s.keys());w.writerow(s.values())
