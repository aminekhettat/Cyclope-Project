"""Lecture des transitoires LTspice binaires, interpolation linéaire entre échantillons."""
import csv,struct,re,sys
from pathlib import Path
src=Path(sys.argv[1])
def steps(p):
 data=p.read_bytes()
 mark='Binary:\n'.encode('utf-16le')
 h,body=data.split(mark,1)
 header=h.decode('utf-16le')
 assert 'real forward stepped' in header
 names=[x[1] for l in header.splitlines() if l.startswith('\t') and (x:=l.split())]
 assert names[0]=='time'
 fmt='<d'+(len(names)-1)*'f'
 out=[]
 for row in struct.iter_unpack(fmt,body):
  t=abs(row[0])
  if out and t<out[-1]['time']:
   yield out
   out=[]
  out.append(dict(zip(names,(t,*row[1:]))))
 yield out
def rise(step,name,limit):
 subset=[s for s in step if s['time']<.00149]
 idx=max(i for i,s in enumerate(subset) if s[name]<limit)
 a,b=subset[idx:idx+2]
 return round(1e6*(a['time']+(b['time']-a['time'])*(limit-a[name])/(b[name]-a[name])),3)
def marche():
 with open('montee.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n')
  w.writerow('banc cas io_us a_us d_us ordre a_avant_en_d io_avant_en_a'.split())
  for p in ['alimentation','nominal']:
   rows=list(steps(src/(p+'H62.raw')))
   assert len(rows)==24
   for i,s in enumerate(rows,1):
    a,b,c=[rise(s,name,v) for name,v in [('V(io)',2.7),('V(ana)',2.6),('V(dig)',1.425)]]
    w.writerow([p,i,a,b,c,int(a<b<c),int(b<900),int(a<500)])
def retour():
 rows=list(steps(src/'retourH62.raw'))
 assert len(rows)==48
 with open('polarite.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n')
  w.writerow('cas pic_total_mA pic_si_Vout_sup_Vin_mA duree_sup15_us'.split())
  for i,s in enumerate(rows,1):
   q=[r for r in s if .001999<=r['time']<=.00264]
   high=lambda r:r['V(out)']>r['V(bus)']+.001
   peak=max([0]+[-r['I(Vmon)'] for r in q if high(r)])
   duration=sum(b['time']-a['time'] for a,b in zip(q,q[1:]) if high(a) and a['I(Vmon)']<-.015)
   w.writerow([i,round(-1000*min(r['I(Vmon)'] for r in q),4),round(peak*1000,4),round(duration*1e6,4)])
marche()
retour()
