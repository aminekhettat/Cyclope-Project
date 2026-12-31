"""Récupérer les maxima des essais TI déjà terminés, sans toucher au calcul."""
import sys,struct,re,csv
from pathlib import Path
d=Path(sys.argv[1]).read_bytes()
p=d.index('Binary:\n'.encode('utf-16le'))+16
h=d[:p].decode('utf-16le')
names=[l.split()[1] for l in h.split('Variables:\n')[-1].splitlines() if len(l.split())>1]
fmt='<d'+(len(names)-1)*'f'
last=-1
done=[]
for row in struct.iter_unpack(fmt,d[p:len(d)-(len(d)-p)%struct.calcsize(fmt)]):
 t=abs(row[0])
 if last<0 or t<last:peak={k:0 for k in names[1:]}
 for k,v in zip(names[1:],row[1:]):peak[k]=max(peak[k],v)
 if last<.00054999<=t:done.append(peak.copy())
 last=t
print(len(done),last,done[-1] if done else '')
with open('avance.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=names[1:],delimiter=';',lineterminator='\n')
 w.writeheader()
 w.writerows(done)
