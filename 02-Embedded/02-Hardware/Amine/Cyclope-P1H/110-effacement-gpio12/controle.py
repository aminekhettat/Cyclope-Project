"""Vérifier mesures et limites RC H110."""
import csv,math,re
from pathlib import Path
import banc
def save(p,rows):
 with open(p+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
def values(name):
 s=Path(name+'H110.log').read_text()
 assert 'Total elapsed time:' in s and 'failed' not in s.lower()
 d={k:float(x) for k,x in re.findall(r'^(\w+): [^=\n]*?=\s*([-+.\deE]+)',s,re.M)}
 for k,t in re.findall(r'^(\w+): [^\n]+ AT ([-+.\deE]+)',s,re.M):d[k]=float(t)
 for k,t in re.findall(r"^(tr[0-9]+)=([-+.\deE]+)",s,re.M):d[k]=float(t)
 return d
v=values('arm')
rows=[]
for x in banc.cases():
 i=str(x['i'])
 r=dict(**x)
 for t in ('un','deux','arret','avant','bruit','suiv','fin'):
  a,b=v['a'+t+i],v['r'+t+i]
  assert (a<.01 or a>.99) and (b<.4 or b>2.3)
  r[t]=str(int(a>.5))+str(int(b>2))
 r.update(clr_ns=round((v['clr'+i]-120e-6)*1e9,3),bas_ns=round((v['low'+i]-120e-6)*1e9,3))
 rows.append(r)
save('sequences',rows)
for mode in ('Q2','commun','RC'):
 a=[r for r in rows if r['mode']==mode]
 assert all(r['un']=='10' and r['deux']=='11' and r['avant'][1]=='0' and r['fin']=='11' for r in a)
 print(mode,len(a),'reset relâché sur parasite',sum(r['bruit'][1]=='1' for r in a))
import sortie
v=values('sortie')
def result(gen,v):
 b=[]
 for x in gen.cases():
  i=str(x['i']);sp=x['mode']=='parasite'
  assert v['avant'+i]<.4
  b.append(dict(**x,stop_us='' if sp else round(v['stop'+i]*1e6-1,4),haut_us='' if sp else round(v['haut'+i]*1e6-1,4),pwd_fin=round(v['fin'+i],4),permission=round(v['horloge'+i])))
 return b
b=result(sortie,v)
save('sortie',b)
for r in b:
 if r['mode']!='parasite':print(*list(r.values())[1:6])
import prise
b=result(prise,values('prise'))
save('prise',b)
for r in (4700,10000):
 for m in ('normal','force','parasite'):
  a=[x for x in b if x['R']==r and x['mode']==m]
  assert len(a)==6
  if m=='parasite':
   print(r,m,sum(x['permission'] and x['pwd_fin']<.4 for x in a))
  else:
   print(r,m,min(x['stop_us'] for x in a),max(x['stop_us'] for x in a),min(x['haut_us']-x['stop_us'] for x in a))
   assert all(x['permission']==0 and x['pwd_fin']>2.13 for x in a)
import horloge
v=values('xclk')
a=[]
for x in horloge.cases():
 i=str(x['i'])
 a.append(dict(**x,pic_V=round(v['pic'+i],4),bas_V=round(v['bas'+i],4),haut_ns=round(v['haut'+i]*1e9,4)))
save('xclk',a)
assert len(a)==42
for c in (15,30):
 for p in (1,7,25):
  print('XCLK',c,p,[x['haut_ns'] for x in a if x['pF']==c and x['phase_ns']==p])
assert len(rows)==24
assert [sum(r['bruit'][1]=='1' for r in rows if r['mode']==m) for m in ('Q2','commun','RC')]==[8,0,6]
