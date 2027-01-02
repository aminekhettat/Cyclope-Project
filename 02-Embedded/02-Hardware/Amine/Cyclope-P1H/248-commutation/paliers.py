"""Contrôle du courant réellement imposé par les sources à limitation sous 2,8 V."""
from pathlib import Path
src=Path('demarrage.py').read_text()
exec(src[:src.index('rows=[]')])
rows=[]
for x,y in [(555,599.9),(600.1,650),(650,700),(700.2,750),(750,790)]:
 if t[-1]<y:break
 mask=(t>=x)&(t<y)
 assert mask.sum()>1
 def v(name):return a['v'][mask,indices['V('+name+')']].astype(float)
 actual=v('rf')*np.clip(v('radio')/2.8,0,1)+v('aux')*np.clip(v('out')/2.8,0,1)
 commanded=v('rf')+v('aux')
 rows.append([src.stem,x,y,mask.sum(),v('out').min(),v('out').max(),v('radio').min(),v('radio').max(),v('pg').max(),commanded.min(),actual.min(),actual.max(),(actual/commanded).min(),hashlib.sha256(c).hexdigest()])
 print(x,y,*[round(x,7) for x in rows[-1][4:-1]])
assert rows
with open(src.stem+'-paliers.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Cas De_us A_us Points Sortie_min_V Sortie_max_V Radio_min_V Radio_max_V PG_max_V Consigne_min_A Charge_min_A Charge_max_A Fraction_min SHA256'.split());w.writerows(rows)
