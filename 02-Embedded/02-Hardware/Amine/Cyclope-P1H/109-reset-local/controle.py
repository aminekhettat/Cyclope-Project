"""Vérifier mesures et limites RC H109."""
import csv,math,re
from pathlib import Path
import banc
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
def values(name):
 s=Path(name+'H109.log').read_text()
 assert 'Total elapsed time:' in s and 'failed' not in s.lower()
 d={k:float(x) for k,x in re.findall(r'^(\w+): [^=\n]*?=\s*([-+.\deE]+)',s,re.M)}
 for k,t in re.findall(r'^(\w+): [^\n]+ AT ([-+.\deE]+)',s,re.M):d[k]=float(t)
 for k,t in re.findall(r"^(tr[0-9]+)=([-+.\deE]+)",s,re.M):d[k]=float(t)
 return d
a=[]
v=values('local')
for x in banc.cases():
 i=str(x['i'])
 t=v.get('chute'+i)
 a.append(dict(**x,**{k:round(v[k+i],6) for k in ('avant','pic','creux','bas','apres')},delai_ns=round((t-1e-6)*1e9,3) if t else ''))
save('local',a)
for m in ('H60','local','local_EN','bloque'):
 for cap in (0,470,2200):
  rows=[x for x in a if x['ajout_pF']==cap and x['mode']==m]
  print(m,cap,*[max(x['pic'] for x in rows if x['phase']==p) for p in ('inhibe','GPIO12')],max(x['bas'] for x in rows),max(x['delai_ns'] or 0 for x in rows))
assert len(a)==72
for x in a:
 if x['mode']=='local':
  assert x['bas']<.01 and x['apres']<.01
  if x['phase']=='inhibe':assert x['pic']<.01
import ordre
v=values('phase')
b=[]
for x in ordre.cases():
 i=str(x['i']);normal=x['scenario']=='normal'
 assert v['avant'+i]<.01
 assert (v['retour'+i]>2.3072)==(normal or x['scenario']=='retour')
 if normal:
  ref=4 if x['ordre']=='H60' else 3
  haut=v['haut'+i]*1e6-ref
  bas=v['bas'+i]*1e6-20
  assert haut>0 and bas>0
 b.append(dict(**x,pic=round(v['pic'+i],5),retour=round(v['retour'+i],5),I_mA=round(v['courant'+i]*1e3,3),ouverture_us=round(haut,5) if normal else '',fermeture_us=round(bas,5) if normal else ''))
assert len(b)==32
save('ordre',b)
for x in b:
 if x['scenario']=='normal':print(x['ordre'],x['pF'],x['ouverture_us'],x['fermeture_us'],b[x['i']+2]['pic'],b[x['i']+2]['I_mA'])
import filtre
v=values('filtre')
f=[]
for x in filtre.cases():
 i=str(x['i'])
 assert v['fin'+i]<.01
 f.append(dict(**x,avant=round(v['avant'+i],5),pic=round(v['pic'+i],5),I_RC_mA=round(-1000*v['imax'+i],3)))
assert len(f)==48
save('filtre',f)
for r in (47,100,150,220):
 rows=[x for x in f if x['R']==r]
 print('RC',r,max(x['I_RC_mA'] for x in rows),*[max(x['pic'] for x in rows if x['maintien_us']==d) for d in (.02,.1,.5,1,3,10)])
print('Remontées après niveau bas',sum(x['avant']<.4 and x['pic']>.5768 for x in f))
