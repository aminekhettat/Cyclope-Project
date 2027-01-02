"""Conserver la descente de 475 à 195 mA de Direct, fenêtres closes uniquement."""
from pathlib import Path
src=Path('../248-commutation/demarrage.py').read_text()
exec(src[:src.index('rows=[]')])
assert src.stem=='Direct'
print(t[-1])
times=[700,700.1,700.2,701,705,710,715,720,725,730,740,750,760,770,780,790,799]
rows=[]
def s(n):return a['v'][:,indices[n]]
for left,right in zip(times,times[1:]):
 if t[-1]<=right:break
 ids=(t>left)&(t<right)
 tt=np.r_[left,t[ids],right]
 def signal(n):return np.interp(tt,t,s(n))
 charge=signal('V(aux)')+signal('V(rf)')
 lower=min(signal('V(radio)').min(),signal('V(out)').min())
 assert lower>2.8 and max(np.diff(tt))<=.025001
 for name in ('V(out)','V(radio)','V(pg)','V(vin)','I(L1)','I(Vsys)'):
  y=signal(name)
  rows.append([left,right,len(tt),name,tt[y.argmin()],min(y),tt[y.argmax()],max(y),min(charge),max(charge),hashlib.sha256(c).hexdigest()])
assert len(rows)>=30
with open('Descente.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Debut_us Fin_us Points Signal Tmin_us Min Tmax_us Max Charge_min_A Charge_max_A SHA256_cir'.split());w.writerows(rows)
print('WROOM max',max(r[7] for r in rows if r[3]=='V(radio)'))
