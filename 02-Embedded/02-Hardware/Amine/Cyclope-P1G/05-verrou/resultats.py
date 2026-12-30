"""Extraire les séries LTspice et vérifier la couverture des quatre bancs."""
import csv,re
from pathlib import Path
def lire(nom,n):
 s=Path(nom+'.log').read_text()
 lignes=[dict(banc=nom,**dict(x.split('=') for x in a.split())) for a in re.findall(r'^\.step (.*)',s,re.M)]
 assert len(lignes)==n and len({str(x) for x in lignes})==n
 for m in s.split('Measurement: ')[1:]:
  cle,_,*val=m.splitlines()
  for i,x in enumerate(lignes):
   j,v,*_=val[i].split()
   assert int(j)==i+1
   x[cle]=float(v)
 return lignes
if __name__=='__main__':
 tout=[]
 for nom in ['temoin','verrou','perte','ouvert']:
  lignes=lire(nom,48 if nom in ('temoin','verrou') else 24)
  tout.extend(lignes)
  if 'cas' in lignes[0]:
   for i in range(8):
    a=[x for x in lignes if int(x['cas'])==i]
    assert len(a)==6
    print(nom,i,*[sum(x[k]>.4 for x in a) for k in ['debut','premier','apres','fin']],sorted({round(x.get('duree',0),3) for x in a}))
  else:
   for r in ('10000','100000'):
    a=[x for x in lignes if x['rappel']==r]
    print(nom,r,min(x['flottant'] for x in a),max(x['flottant'] for x in a),max(x['tardif'] for x in a))
 with open('mesures.csv','w') as f:
  w=csv.DictWriter(f,dict.fromkeys(k for x in tout for k in x),delimiter=';')
  w.writeheader()
  w.writerows(tout)
