"""Vérifier mesures et limites RC H113."""
import csv,math,re
from pathlib import Path
import banc
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
def values(name):
 s=Path(name+'H113.log').read_text()
 assert 'Total elapsed time:' in s and 'failed' not in s.lower()
 d={k:float(x) for k,x in re.findall(r'^(\w+): [^=\n]*?=\s*([-+.\deE]+)',s,re.M)}
 for k,t in re.findall(r'^(\w+): [^\n]+ AT ([-+.\deE]+)',s,re.M):d[k]=float(t)
 for k,t in re.findall(r"^(tr[0-9]+)=([-+.\deE]+)",s,re.M):d[k]=float(t)
 return d
a=[]
for nom in ('direct','inverse'):
 v=values(nom)
 for x in banc.cases():
  i=str(x['i'])
  a.append(dict(cablage=nom,**x,**{k:round(v[k+i],5) for k in ('avant','pic','apres','bas','creux')},**{k+'_ms':round(v[k+i]*1e3-38.1,6) if x['mode']=='nominal' else '' for k in ('clk','haut')}))
save('chrono',a)
for m in banc.modes():
 print(m,*[str(int(x['pic']>2.3))+str(int(x['apres']>2.3)) for x in a if x['mode']==m])
import broches
v=values('broches')
p=[]
for x in broches.cases():
 i=str(x['i'])
 p.append(dict(**x,**{k:round(v[k+i]*scale,5) for k,scale in dict(bas=1,haut=1,trou=1e9,veille=1e6,rappel=1e6,niveau=1).items()},delai_us=round(v['clk'+i]*1e6-1,5)))
save('entrees',p)
for r in (10000,47000,100000):
 for m in ('normal','flottant','trou10','trou100','trou1000'):
  b=[q for q in p if q['R']==r and q['mode']==m]
  print(r,m,*[max(q[k] for q in b) for k in ('bas','veille','rappel','delai_us')],min(q['trou'] for q in b))
import alimentation
v=values('alim')
t=[]
for x in alimentation.cases():
 i=str(x['i'])
 t.append(dict(**x,**{k:round(v[k+i]*scale,6) for k,scale in dict(avant=1,haut=1,veille=1e6,courant=1e6,fuite=1e6,fin=1).items()}))
save('alimentation',t)
for q in t:print(*q.values())
import cible
v=values('cible')
q=[]
for x in cible.cases():
 i=str(x['i'])
 q.append(dict(**x,**{k:round(v[k+i],5) for k in ('avant','pic','apres','bas','creux')},**{k+'_ms':round(v[k+i]*1e3-38.1,6) if x['mode']=='nominal' else '' for k in ('clk','haut')}))
save('cible',q)
for m in cible.modes():
 print('cible',m,*[str(int(x['pic']>2.3))+str(int(x['apres']>2.3)) for x in q if x['mode']==m])
import temoin
v=values('temoin')
b=[]
with open('../112-duree-confirmation/cycle.csv') as f:
 refs=list(csv.DictReader(f,delimiter=';'))
for x in temoin.cases():
 i=str(x['i'])
 ref=refs[x['i']]
 assert x['mode']==ref['mode'] and x['coin']==int(ref['coin'])
 b.append(dict(**x,H112=float(ref['pic']),inverse=round(v['pic'+i],5),avant=round(v['avant'+i],5),apres=round(v['apres'+i],5)))
save('temoin',b)
assert len(a)==112 and len(p)==30 and len(t)==20 and len(q)==40 and len(b)==20
assert all(x['avant']<.4 and x['bas']<.4 for x in q)
for mode,n in [('tardif',0),('nominal',2),('salve_1ms_fusion',0),('coince_avant',2),('salve_15ms_fusion',1),('salve_35ms_fusion',2)]:
 assert sum(x['pic']>2.3 for x in q if x['mode']==mode)==n
assert sum(x['apres']>2.3 for x in q if x['mode']=='defaut_reprise')==1
assert all(x['creux']>2.3 for x in q if x['mode']=='V33_apres')
for x in b:
 if abs(x['H112']-x['inverse'])>.1:print('différence',x)
assert sum(abs(x['H112']-x['inverse'])>.1 for x in b)==2
assert all(x['H112']>2.3 and x['inverse']<.4 for x in b if x['mode']=='tardif')
assert all(x['avant']<.4 and x['apres']<.4 for x in b)
for nom in ('direct','inverse'):
 assert all((x['pic']>2.3)==(nom=='direct') for x in a if x['mode']=='tardif' and x['cablage']==nom)
for chemin in ('','RC/'):
 with open(chemin+'nomenclature.csv') as f:
  bom=list(csv.reader(f,delimiter=';'))[1:]
 assert len(bom)==10
 assert len(set(x[3] for x in bom))==6
 print(chemin or 'temporisé',len(bom),'placements')
