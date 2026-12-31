"""Contrôle du premier cas complet avec le fichier binaire LTspice 26.2.1."""
import numpy as np,sys
from pathlib import Path
src=Path(sys.argv[1])
buf=src.read_bytes()
header=buf.split('Binary:\n'.encode('utf-16le'),1)[0].decode('utf-16le')
assert 'No. Variables: 10' in header and '8\tI(Vsys)' in header
n=len((header+'Binary:\n').encode('utf-16le'))
a=np.frombuffer(buf,dtype=[('t','<f8'),('v','<f4',(9,))],count=(len(buf)-n)//44,offset=n)
t=abs(a['t'])
k=np.where(np.diff(t)<-1e-4)[0]
if len(k)==8 and t[-1]>=759.99e-6 and 'Total elapsed time' in src.with_suffix('.log').read_text():k=np.append(k,len(t)-1)
results=[]
for i,end in enumerate(k):
 start=k[i-1]+1 if i else 0
 assert t[end]>=759.99e-6
 seg=slice(start,end+1)
 x=t[seg]*1e6
 y=a['v'][seg].astype(float)
 sel=(x>=570)&(x<=675)
 current=-y[sel,7]
 print(i,len(x),round(x[-1],5),*[round(v,5) for v in (min(y[sel,5]),min(y[sel,1]),max(current),np.trapezoid(current,x[sel])/(x[sel][-1]-x[sel][0]),np.sqrt(np.trapezoid(current**2,x[sel])/(x[sel][-1]-x[sel][0])))])
 # Exclure les fronts interpolés. Isoler les intervalles continus de franchissement entre points mesurés.
 low=(y[:,5]<3.15)&sel
 starts=np.flatnonzero(low&~np.roll(low,1))
 ends=np.flatnonzero(low&~np.roll(low,-1))
 assert len(starts)==len(ends)
 below=sum(x[ends]-x[starts])
 longest=max(x[ends]-x[starts],default=0)
 results.append([i,(60,150,460)[i%3]+(30,50,70)[i//3],*[round(v,5) for v in (min(y[sel,5]),min(y[sel,1]),max(current),below,longest)],len(starts)])
 if i==0:
  with open('premier.csv','w') as f:
   f.write('us;vin_min_V;esp_min_V;entree_max_A\n')
   for j in range(550,720):
    m=y[(x>=j)&(x<j+1)]
    f.write(f'{j};{min(m[:,5]):.6f};{min(m[:,1]):.6f};{max(-m[:,7]):.6f}\n')

with open('transitoires.csv','w') as f:
 f.write('index;total_mOhm;SYS_min;ESP_min;I_entree_max;us_sous_3V15;us_max_continu;intervalles\n')
 for row in results:f.write(';'.join(map(str,row))+'\n')
