"""Comparer les enveloppes sur tous les cas de LTspice."""
import csv,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def save(n,rows):
 with open(n+'.csv','w',newline='') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
projets=['court','double']
a=lire('analogique35',32)
for x in a:x['projet']=projets[int(x['rev'])]
save('analogique35',a)
for p in projets:
 r=[x for x in a if x['projet']==p];assert len(r)==16
 print(p,max(x['drop'] for x in r),min(x['creux'] for x in r))
b=lire('fronts35',128)
c=[]
for rev in range(8):
 r=[x for x in b if int(x['rev'])==rev];assert len(r)==16
 p=projets[rev//4];n=['CMCLK','MCLK_ESP','CPCLK','PCLK'][rev%4]
 for x in r:x.update(projet=p,signal=n)
 s=dict(projet=p,signal=n,haut_V=max(x['high'] for x in r),bas_V=min(x['low'] for x in r),retard_max_ps=round(max(x['delay'] for x in r)*1e12,2))
 c.append(s)
save('fronts35',b);save('synthese',c)
