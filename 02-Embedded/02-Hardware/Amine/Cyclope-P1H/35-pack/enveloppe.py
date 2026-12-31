"""Étude paramétrique de dégagement, dimensions nominales du catalogue en mm."""
import csv,sys,hashlib
from pathlib import Path
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=='d9cf7dd4fe997f48129797acb9022978a6365ab8db8720e9f8c24c064a69d8a2'
with open(src) as f:
 cells=[r[:5] for r in list(csv.reader(f,delimiter=';'))[1:] if 1200<=float(r[1])<=1600]
assert len(cells)==63
with open('enveloppe.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('ref mAh L Z Y scenario PCM gonflement reserve_face enveloppe_face Jx Jy Jz Jmin'.split())
 for name,mah,l,z,y in cells:
  l,z,y=map(float,(l,z,y))
  for desc,pcm,swell,t,sleeve in [('nominal',0,0,0,0),('sans_PCM_ajoute',0,.10,.3,.2),('compact',2,.05,.3,.2),('severe',3,.10,.3,.2),('fort',4,.15,.3,.2)]:
   # Chambre 48 x 14 x 27. CTN et colle 1 mm sur une seule grande face.
   j=[(48-l-pcm)/2-t-sleeve,(14-y*(1+swell)-1)/2-t-sleeve,(27-z)/2-t-sleeve]
   w.writerow([name,mah,l,z,y,desc,pcm,swell,t,sleeve,*[round(x,4) for x in j+[min(j)]]])
with open('enveloppe.csv') as f:
 a=list(csv.DictReader(f,delimiter=';'))
for d in dict.fromkeys(r['scenario'] for r in a):
 x=[r for r in a if r['scenario']==d]
 print(d,len(x),sum(float(r['Jmin'])>=0 for r in x),sum(float(r['Jmin'])>0 for r in x),[(r['ref'],r['Jmin']) for r in x if float(r['Jmin'])>0])
