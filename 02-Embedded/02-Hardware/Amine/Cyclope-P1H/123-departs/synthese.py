"""Comparer le DRC exporté par réseau sur les mêmes onze chaînes vidéo."""
from pathlib import Path
import csv
rows=[]
for file in [Path('../122-couloirs/Reseaux.csv'),*[Path('essais/'+n+'.csv') for n in ('P','F4','B','V1','V2','N','R','T')],Path('Reseaux.csv')]:
 nets={n:(int(count),float(l),int(v)) for n,count,l,v in list(csv.reader(open(file),delimiter=';'))[1:]}
 power=['USB5','VBUS','VSYS','BAT','GND','V33','AVDD','LX1','LX2']
 names=['D'+str(i) for i in range(8)]+['PCLK','HREF','VSYNC']
 ok=[n for n in names if nets[n][0]==nets['A_'+n][0]==0]
 rows.append([file.parent.name if file.stem=='Reseaux' and file.parent.name else ('S' if file.stem=='Reseaux' else file.stem),sum(v[0] for v in nets.values()),sum(v[0]>0 for v in nets.values()),sum(nets[n][0] for n in power),len(ok),' '.join(ok),sum(v[2] for v in nets.values()),round(sum(v[1] for v in nets.values()),2)])
with open('Comparatif.csv','w') as f:csv.writer(f,delimiter=';',lineterminator='\n').writerows([['Cas','Ouverts','Réseaux incomplets','Ouverts puissance prioritaire','DVP continus sur 11','Voies continues','Vias','Longueur mm'],*rows])
