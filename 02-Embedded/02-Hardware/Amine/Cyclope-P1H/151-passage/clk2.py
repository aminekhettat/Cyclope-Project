"""Comparer LTspice au modèle à deux pôles de la temporisation montée."""
import math,csv,re
from pathlib import Path
src=Path('clkH149.log').read_text()
assert 'Total elapsed time:' in src and 'fail' not in src.lower()
cases=re.findall(r'^\.step k=(\S+) cl=(\S+) inj=(\S+)',src,re.M)
assert len(cases)==18 and len(set(cases))==18
def data(n):
 lines=src.split('Measurement: '+n+'\n')[1].splitlines()[1:19]
 assert [int(l.split()[0]) for l in lines]==list(range(1,19))
 return [float(l.split()[1]) for l in lines]
up,dn,hi,lo=map(data,('up','dn','hi','lo'))
with open('Temporisation.csv','w') as stream:
 w=csv.writer(stream,delimiter=';',lineterminator='\n')
 w.writerow(['Coin','Charge_pF','Injection_uA','Montee_70_us','Descente_30_us','Haut_V','Bas_V','Ecart_max_us'])
 for i,row in enumerate(cases):
  k,c,j=map(float,row)
  r=47000*(1+.01*k);s=r/10;cap=4.7e-9*(1+.05*k)
  a=r*cap+(r+s)*c;b=r*s*cap*c
  t=(a+math.sqrt(a*a-4*b))/2;u=b/t
  def step(x):return 3.3*(1-(t*math.exp(-x/t)-u*math.exp(-x/u))/(t-u))
  def value(x,fall):
   return (r+s)*j+(step(x+.001995)-step(x) if fall else step(x))
  def cross(fall):
   l,h=0,.001
   for _ in range(50):
    m=(l+h)/2
    if (value(m,fall)<(.99 if fall else 2.31)) != fall:l=m
    else:h=m
   return h
  err=1e6*max(abs(up[i]-cross(False)),abs(dn[i]-cross(True)))
  assert err<.1 and min(up[i],dn[i])>0
  w.writerow([int(k),round(c*1e12),round(j*1e6),round(up[i]*1e6,4),round(dn[i]*1e6,4),round(hi[i],6),round(lo[i],6),round(err,6)])
for a in (up,dn,hi,lo):print(min(a),max(a))
