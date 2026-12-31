from collections import Counter
import csv,re
from pathlib import Path
src=Path('drc.rpt').read_text()
a=Counter()
for kind,t in re.findall(r'^\[(\w+)\].*?\n.*?\n(.*)$',src,re.M):
 assert kind in ('via_dangling','unconnected_items'),kind
 net=t.split('[')[1].split(']')[0].split('/')[-1]
 a[net,kind]+=1
with open('reprise.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['Réseau','Liaisons manquantes','Vias à reprendre'])
 for n in sorted(set(n for n,k in a)):w.writerow([n,a[n,'unconnected_items'],a[n,'via_dangling']])
assert sum(a.values())==251
