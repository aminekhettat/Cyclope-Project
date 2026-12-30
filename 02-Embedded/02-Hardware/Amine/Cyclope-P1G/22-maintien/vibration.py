from pathlib import Path
import math,csv,re
s=Path('rigidite22.log').read_text()
a=[dict((x.split('=')[0],float(x.split('=')[1])) for x in l.split()) for l in re.findall(r'^\.step (.*)',s,re.M)]
assert len(a)==48
for table in s.split('Measurement: ')[1:]:
 name,_,*val=table.splitlines()
 for i,r in enumerate(a):
  n,v,*_=val[i].split();assert int(n)==i+1
  r[name]=float(v[1:].split(',')[0])
for r in a:
 l,m,e,y,d=[r[k] for k in ('span','masse','ep','el','amort')]
 k=4*y*(.041 if l<.03 else .020)*e**3/l**3
 r['Hz']=round(math.sqrt(k/m)/(2*math.pi),2)
 peak=9.81*m/k/(2*d*math.sqrt(1-d*d))
 r['ecart_pct']=round(100*(r['amplitude']/peak-1),3)
 r['mm_pic_5g']=round(r['amplitude']*5000,5)
 r['mm_bande_5g']=round(r['bande']*5000,5)
 r['MPa_colle_moyen_5g']=round(5*9.81*m*math.sqrt(1+4*d*d)/(2*d*2*.6*39),4)
for l in [.020,.041]:
 b=[r for r in a if r['span']==l]
 print(l,min(r['Hz'] for r in b),*[max(r[k] for r in b) for k in ('Hz','mm_pic_5g','mm_bande_5g','MPa_colle_moyen_5g')],max(abs(r['ecart_pct']) for r in b))
assert max(abs(r["ecart_pct"]) for r in a)<0.1
with open('vibration.csv','w') as stream:
 w=csv.DictWriter(stream,a[0],delimiter=';');w.writeheader();w.writerows(a)
