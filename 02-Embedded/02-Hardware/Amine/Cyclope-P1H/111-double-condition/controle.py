"""Vérifier mesures et limites RC H111."""
import csv,math,re
from pathlib import Path
import banc
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
def values(name):
 s=Path(name+'H111.log').read_text()
 assert 'Total elapsed time:' in s and 'failed' not in s.lower()
 d={k:float(x) for k,x in re.findall(r'^(\w+): [^=\n]*?=\s*([-+.\deE]+)',s,re.M)}
 for k,t in re.findall(r'^(\w+): [^\n]+ AT ([-+.\deE]+)',s,re.M):d[k]=float(t)
 for k,t in re.findall(r"^(tr[0-9]+)=([-+.\deE]+)",s,re.M):d[k]=float(t)
 return d
def analyse(name,gen):
 v=values(name)
 rows=[]
 for x in gen.cases():
  i=str(x['i'])
  r=dict(**x)
  for m in ('avant','actif','apres','fin','run'):
   r[m]=round(v[m+i],5)
  for k,o in [('clk',45),('haut',45),('bas',100)]:
   r[k+'_us']=round(v[k+i]*1e6-o,5) if k+i in v else ''
  rows.append(r)
 save(name,rows)
 return rows
a=analyse('arm',banc)
for r in a[1::2]:print(r['mode'],r['avant'],r['actif'],r['apres'])
import condition
b=analyse('condition',condition)
for r in b[1::2]:print('condition',r['mode'],r['avant'],r['actif'],r['apres'])
import reprise
v=values('reprise')
d=[]
for x in reprise.cases():
 i=str(x['i'])
 assert v['avant'+i]>.99 and v['bas'+i]<.01
 d.append(dict(**x,residu_V=round(v['rc'+i],5),Q2=round(v['fin'+i])))
save('reprise',d)
for t in (5,20,40,80,150):
 print(t,[(x['mode'],x['coin'],x['residu_V'],x['Q2']) for x in d if x['maintien_us']==t and x['mode'] in ('normal','retard')])
assert len(a)==32 and len(b)==50 and len(d)==40
for m,k,l in [('sans_premier',a,1),('sans_premier',b,0),('cas12',b,1),('double_defaut',b,0),('sans_premier_tardif',b,1)]:
 assert sum(r['actif']>2 for r in k if r['mode']==m)==2*l
assert all(x['fin']<.4 for x in b)
assert all(x['Q2']==0 for x in d if x['mode'] in ('relache','core'))
import fenetre
cases=list(fenetre.cases())
f=[]
for rd in (1e12,45000,10000):
 rows=[x for x in cases if x['rd']==rd]
 ok=[x for x in rows if x['t12'] is not None]
 f.append(dict(R_vers_GND=rd,n=len(rows),seuil_inaccessible=len(rows)-len(ok),Vmin=min(x['req'] for x in rows),temps_req_max=max(x['t12'] for x in ok) if ok else None,charge_min=min(x['charge_min'] for x in rows),charge_max=max(x['charge_max'] for x in rows),init_max=max(x['init'] for x in rows)))
save('fenetre',f)
print(len(cases),'coins analytiques')
for x in f:print(x)
import perturbation,collections
compte=collections.Counter(perturbation.balayage())
save('perturbation',[dict(scenario=e,largeur_ns=w,resultat=k,n=n) for (e,w,k),n in sorted(compte.items())])
for e in ('attente','perte12','normal','arret'):
 totals={k:sum(n for (s,w,t),n in compte.items() if s==e and k==t) for k in ('inhibe','autorise','front_proche','indu')}
 assert sum(totals.values())==9420
 print(e,totals)
print('exemple perte12 et parasite 500 ns',compte['perte12',500,'indu'])
