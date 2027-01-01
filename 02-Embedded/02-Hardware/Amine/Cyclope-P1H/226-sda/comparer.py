from pathlib import Path
import csv,json,re,sys
def lire(f):
 with open(f) as stream:return list(csv.DictReader(stream,delimiter=';'))
def emit(n,cols,rows):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(cols.split());w.writerows(rows)
rev=Path.cwd().name.split('-')[0]
def isolations(file):
 r=json.loads(Path(file).read_text())
 obs={}
 for v in r['violations']:
  if v['type']!='clearance':continue
  key=tuple(sorted(t['uuid'] for t in v['items']))
  val=float(re.search('réel ([0-9.]+)',v['description']).group(1))
  assert key not in obs
  obs[key]=[val,*[t['description'].split(',')[0] for t in v['items']]]
 return obs
a=isolations('../223-led/reference.json');b=isolations('reference.json')
rows=[]
for k in sorted(a.keys()|b.keys()):
 if k in a and k in b and a[k][0]==b[k][0]:continue
 rows.append([*k,*((b.get(k) or a[k])[1:]),a.get(k,[None])[0],b.get(k,[None])[0]])
emit('Isolements','UUID1 UUID2 Objet1 Objet2 H223_mm Essai_mm',rows)
for t in rows:print(t[2:])
out=[]
for pas in ('0.16','0.11'):
 a,b=[lire(x+'-V33-'+pas+'.csv') for x in ('../164-diodes/164',rev)]
 assert len(a)==len(b)==6
 for r,s in zip(a,b):
  i=r['Port'];assert i==s['Port']
  for t in a:
   j=t['Port']
   out.append([pas,i,j,r[j],s[j],1000*(float(s[j])-float(r[j]))])
 print(pas,max(abs(t[-1]) for t in out if t[0]==pas))
emit('Plan','Pas_mm Mesure Injection H223_mOhm Essai_mOhm Delta_uOhm',out)
