"""Vérifier mesures et limites RC H112."""
import csv,math,re
from pathlib import Path
import banc
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
def values(name):
 s=Path(name+'H112.log').read_text()
 assert 'Total elapsed time:' in s and 'failed' not in s.lower()
 d={k:float(x) for k,x in re.findall(r'^(\w+): [^=\n]*?=\s*([-+.\deE]+)',s,re.M)}
 for k,t in re.findall(r'^(\w+): [^\n]+ AT ([-+.\deE]+)',s,re.M):d[k]=float(t)
 for k,t in re.findall(r"^(tr[0-9]+)=([-+.\deE]+)",s,re.M):d[k]=float(t)
 return d
v=values('duree')
rows=[]
for x in banc.cases():
 i=str(x['i'])
 r=dict(**x)
 for tag in ('ref','plus','depl'):
  r[tag]=round(v['pic'+tag+i])
  r[tag+'_arret']=round(v['fin'+tag+i])
  r[tag+'_us']=round(v['t'+tag+i]*1e6-47,4) if x['mode']=='normal' else ''
 r['pic_V']=round(v['vmax'+i],4)
 rows.append(r)
save('duree',rows)
for r in rows:print(r['mode'],r['coin'],r['ref'],r['plus'],r['depl'],r['pic_V'])
import decharge
a=[]
v=values('decharge')
for x in decharge.cases():
 i=str(x['i'])
 a.append(dict(**x,**{k:round(v[k+i]*scale,5) for k,scale in dict(pic=1,ligne=1,diode=1000,injection=1000,charge=1e9,residu=1).items()},montee_us=round(v['monte'+i]*1e6-1,4) if x['mode']=='normal' else '',descente_us=round(v['chute'+i]*1e6-91,4) if x['mode']=='normal' else ''))
save('decharge',a)
for r in (0,100,220,330):
 for m in ('salve_90','salve_99','normal','flottant','V33_nul'):
  b=[q for q in a if q['R']==r and q['mode']==m]
  print(r,m,*[max(q[k] for q in b) if b[0][k]!='' else '-' for k in ('pic','ligne','diode','injection','charge','montee_us','descente_us')])
import chute
v=values('chute')
c=[]
for x in chute.cases():
 i=str(x['i'])
 c.append(dict(**x,**{k:round(v[k+i]*scale,6) for k,scale in dict(pick=1000,pica=1000,chk=1e9,cha=1e9,fin=1).items()}))
save('chute',c)
for r in (0,330,1000,4700):
 for tau in (.002,1.6,16,264,1452):
  b=[q for q in c if q['R']==r and q['tau_us']==tau]
  print('chute',r,tau,*[max(q[k] for q in b) for k in ('pick','pica','chk','cha','fin')])
import long
v=values('long')
assert "t35" not in v and v["ok35"]<.01 and v["pic35"]<2.32
assert [l for l in Path("longH112.log").read_text().splitlines() if "fail" in l.lower()]==["Measurement \"t35\" FAIL'ed"]
t=[]
for x in long.cases():
 i=str(x['i'])
 t.append(dict(**x,pic=round(v['pic'+i],5),Q2=round(v['ok'+i]),reprise=round(v['apres'+i]),repos=round(v['repos'+i],5),us="pas_de_front" if i=="35" else round(v['t'+i]*1e6-102,4) if x['mode']=='normal' else ''))
save('long',t)
for r in (4700,47000,100000):
 for m in ('normal','45us','100us','salve','longue','coince','retour'):
  print(r,m,[(q['Q2'],q['reprise'],q['pic'],q['us']) for q in t if q['R']==r and q['mode']==m])
import cycle
v=values('cycle')
y=[]
for x in cycle.cases():
 i=str(x['i'])
 y.append(dict(**x,**{k:round(v[k+i],5) for k in ('avant','pic','apres','fin')},haut_us=round(v['haut'+i]*1e6-7202,4) if x['mode'] in ('normal','parasite') else ''))
save('cycle',y)
for x in y:print(*(s if s!='' else '-' for s in x.values()))
import rail
v=values('rail')
z=[]
for x in rail.cases():
 i=str(x['i'])
 z.append(dict(**x,**{k:round(v[k+i]*scale,6) for k,scale in dict(pick=1000,pica=1000,chk=1e9,cha=1e9,fin=1).items()}))
save('rail',z)
for r in (0,4700):
 for tau in (.002,1.6,16,264,1452):
  b=[q for q in z if q['R']==r and q['tau_us']==tau]
  print('rail',r,tau,*[max(q[k] for q in b) for k in ('pick','pica','chk','cha','fin')])
assert [len(x) for x in (rows,a,c,t,y,z)]==[28,48,40,42,20,20]
for x in y:
 assert max(x['avant'],x['apres'])<.4
 assert (x['pic']>2.3)==(x['mode'] in ('normal','parasite','tardif','reprise','reset') or (x['mode']=='longue' and x['coin']==0))
assert all(x['depl']==0 for x in rows if x['mode'] in ('perte_rapide','perte_lente','coince','court','sans_premier'))
assert all(x['depl']==1 for x in rows if x['mode']=='salve_90')
