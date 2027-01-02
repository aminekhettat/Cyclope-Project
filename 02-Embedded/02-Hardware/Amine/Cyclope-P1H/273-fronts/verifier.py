"""Comparer le même banc LTspice à la propagation linéaire et séparer les hypothèses."""
from pathlib import Path
import hashlib,csv,re
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
def values(n):
 log=Path(n+'.txt').read_text()
 assert log.splitlines()[0]==hashlib.sha256(Path(n+'.cir').read_bytes()).hexdigest()
 assert 'Total elapsed time:' in log
 rows=dict(re.findall(r'^pic(\d+): .*?=([-+.eE0-9]+)',log,re.M))
 assert len(rows)==9
 return rows
a,b=values('Paires'),values('Explicite')
old=Path('Paires.cir').read_text();new=Path('Explicite.cir').read_text()
assert new.count(' Rpar=1T')==36 and new.replace(' Rpar=1T','')==old
res=[]
for r in read('Paires'):
 key=r['Id'];va=float(a[key]);vb=float(b[key]);v=float(r['Max_V'])
 res.append([*list(r.values()),va,vb,1000*(va-v),1000*(vb-v)])
with open('Controle.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Id Origine Carte Cport_pF Ecart_ns Calcul_V Temps_ns Implicite_V Explicite_V Implicite_mV Explicite_mV'.split());w.writerows(res)
print('Ecarts mV',max(abs(r[-2]) for r in res),max(abs(r[-1]) for r in res))
for name,count in [('Impulsions',1890),('Verification',24),('Decalage',90),('Demarrage',270)]:
 rows=read(name)
 assert len(rows)==count
 if name in ('Decalage','Demarrage'):
  print(name,max(float(r['Delta_V']) for r in rows))
  if name=='Demarrage':
   for k in ('H227','V1','V2'):
    for vs in (3.32,4.4):
     group=[r for r in rows if r['Carte']==k and float(r['Source_V'])==vs]
     print(k,vs,[round(max(float(r['Max_V']) for r in group if float(r['Descente_ns'])==t),4) for t in (2,5,10,20)])
