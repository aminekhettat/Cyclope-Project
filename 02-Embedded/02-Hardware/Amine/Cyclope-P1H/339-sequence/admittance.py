import numpy as np
import csv
from pathlib import Path
def matrix(net,*_):
 src=sorted(Path("../334-cuivre").glob(f"J-{net}-*-Z.csv"))[0]
 with src.open() as f:z=list(csv.DictReader(f,delimiter=";"))
 assert max(float(t["Residuel_A"]) for t in z)<1e-7
 return {i["Port"]:{j["Port"]:float(i[j["Port"]])/1000 for j in z} for i in z}
def circuit(net,root,nodes,rev):
 z=matrix(net,rev,True)
 m=1.1965*np.array([[z[i][j] for j in nodes] for i in nodes])
 if net=='GND':
  t=np.eye(len(nodes));keys=list(nodes)
  t[keys.index('pack'),keys.index('pack')]=-1
  for s in ('radio','ldo'):t[keys.index(s),keys.index('buck')]=1
  m=t@m@t.T
 assert np.linalg.eigvalsh(m).min()>1e-8
 Y=np.linalg.inv((m+m.T)/2)
 assert np.max(abs(m@Y-np.eye(len(nodes))))<1e-5
 lines=[]
 for i,p in enumerate(nodes.values()):
  for j,q in enumerate(nodes.values()):
   if i==j:
    lines.append(f'R{net}_{i} {p} {root} {1/Y[i,i]:.12g}')
    continue
   lines.append(f'G{net}_{i}_{j} {p} {root} {q} {root} {Y[i,j]:.12g}')
 return lines
