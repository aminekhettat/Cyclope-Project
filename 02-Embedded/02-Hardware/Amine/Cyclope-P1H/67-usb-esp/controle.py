from pathlib import Path
import csv,sys
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0],delimiter=';',lineterminator='\n')
  w.writeheader()
  w.writerows(rows)
def read(name,n):
 base=name+'H67'
 log=Path(base+'.log').read_text().lower()
 assert 'total elapsed time' in log and not any(s in log for s in ('warning:', 'failed','error:', 'not found'))
 return lire(base,n)
def threshold(name,n):
 rows=read(name,n)
 for r in rows:
  d=float(r['delta'])
  top=float(r.get('rh',4990))*(1+d)
  if name=='ajuste':top+=float(r.get('rh',4990))*33/4990*(1+(.02 if d>0 else -.02))
  if name=='partage':top=4980*(1+d)+43*(1+(.02 if d>0 else -.02))
  k=1+top/(float(r.get('rh',4990))*.1*(1-d))
  for col,f in [('rise',1.03),('fall',1)]:
   assert abs(.405*(1+.02*float(r['corner']))*k*f+top*float(r['leak'])-r[col])<2e-6
  r['fenetre']=r['fall']>=4.35 and r['rise']<=4.75
 save(name,rows)
 print(name,sum(x['fenetre'] for x in rows),min(r['fall'] for r in rows),max(r['rise'] for r in rows))
def detach(name,n):
 a=read(name,n)
 for x in a:
  x['marge_mV']=round(1000*(.405*(1+.02*float(x['tol']))*.95-x['sense3']),5)
  x['sous_seuil']=x['marge_mV']>=0
  x['budget']=x['istart']<=.0025
  x['deux']=x['sous_seuil'] and x['budget']
 save(name,a)
 for co in sorted(set(x['downstream'] for x in a)):
  z=[r for r in a if r['downstream']==co]
  print(name,co,len(z),sum(x['sous_seuil'] for x in z),sum(x['budget'] for x in z),sum(x['deux'] for x in z))
if __name__=='__main__':
 threshold('seuil',32)
 detach('retrait',72)
 threshold('ajuste',32)
 detach('decharge',72)
 threshold('partage',16)
 detach('partageRC',36)
