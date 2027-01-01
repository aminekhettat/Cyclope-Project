"""Contrôle des exports figés. Recalcul des budgets de niveaux et de temps."""
import csv,math,re,itertools
from pathlib import Path
def read(n):
 with open(n+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
def save(n,rows):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
def log(n):
 s=Path(n+'H85.log').read_text()
 assert 'Total elapsed time:' in s and not re.search('failed|not found|error:',s,re.I),n
 d={}
 for k,x in re.findall(r'^(\w+): (.*)$',s,re.M):
  if ' AT ' in x:d[k]=float(x.split(' AT ')[1])
  elif x.startswith(('V(', 'MAX(')):d[k]=float(x.split('=')[-1].split()[0])
 return d
v=read('video');od=read('od');eye=read('fenetres')
assert len(v)==37 and len(od)==48 and len(eye)==180
assert all(x['up']==x['down']=='1' for x in v)
assert read('pistes')==read('../16-dvp/pistes')
assert read('kicad')==read('../82-entree/kicad')
assert all(x['attendu']==x['lu'] and x['etat']=='InStock' for x in read('catalogue'))
for path in 'dab':
 assert {x['line'] for x in v if x['path']==path}=={x['net'].lower() for x in read('pistes') if x['net'] in ('HREF','PCLK','VSYNC') or x['net'].startswith('D')}
for n in ('od','video'):log(n)
levels=[]
for u,g,f in itertools.product((2.67266,2.716,2.8,2.884),(-.05,0,.05),(.9,.95,1)):
 for mode,hi,lo in [('direct',.75*3.465,.25*3.094),('tampon',2,.8 if u>=2.7 else .7)]:
  levels.append(dict(mode=mode,DOVDD=u,DGND=g,f=f,VOH=round(u*f+g,6),VOL=round(u*(1-f)+g,6),MH_mV=round(1000*(u*f+g-hi),3),ML_mV=round(1000*(lo-u*(1-f)-g),3)))
save('niveaux',levels)
summary=[]
for m in [12,24,40,48,54,108]:
 for path in 'dab':
  g=[x for x in eye if x['path']==path and int(x['MHz'])==m]
  assert len(g)==10
  summary.append(dict(MHz=m,mode=path,avant_ns=min(float(x['before']) for x in g),apres_ns=min(float(x['after']) for x in g)))
save('timing',summary)
rows=[]
for r in (1000,1500,2200,3300,4700):
 for weak in (10000,45000,100000,1e12):
  high=(2.716-1e-6*1.01*r)/(1+1.01*r/weak)
  rows.append(dict(R=r,R_interne_vers_GND=weak,Vhaut=round(high,5),Marge_ESP_mV=round(1000*(high-.75*3.465),3),I_bas_mA=round(2884/(r*.99),3),Cmax_ideal_pF=round(300000/(math.log(9)*r*1.01),2)))
save('rappels',rows)
a=log('rails');b=log('panne');c=log('retour')
assert a['risei']<a['risea']<a['rised']<.007
assert a['td']<a['zd']<a['ta']<a['za']<a['ti']<a['zi']
assert a['residual']<.1<a['unwanted'] and a['recovered']<.1
assert b['ti']<b['td'] and b['avlive']>2.6 and b['dlive']>1.425
assert c['allhigh']>c['tristate']>c['original']>c['isolated']
print('37 signaux, 48 commandes, 72 niveaux, 180 fenêtres, 5 journaux terminés')
