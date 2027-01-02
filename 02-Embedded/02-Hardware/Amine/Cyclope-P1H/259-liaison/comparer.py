"""Comparer les coins identiques et toutes les paires de dispersions indépendantes."""
import csv,itertools
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
tab=read('Sensibilite')
ref=read('Rejeu')
assert len(tab)==135
rows=[]
for begin,end in [(555,599.9),(600,600.1),(600.1,601),(601,603),(600,603)]:
 def sel(r):return float(r['De_us'])==begin and float(r['A_us'])==end
 cases=[r for r in tab if sel(r)]
 def key(r):return tuple(float(r[k]) for k in ('Fraction','ESR_ohm','ESL_nH'))
 assert len(cases)==len({key(r) for r in cases})==27
 nominal,=[s for s in cases if key(s)==(.5,.02,.5)]
 for name in ('V1','C22'):
  check,=[r for r in ref if r['Cas']==name and sel(r)]
  assert abs(float(check['Vmin_V'])-float(nominal[name+'_min_V']))<1e-5
 for typ,group in [('Apparies',zip(cases,cases)),('Independants',itertools.product(cases,repeat=2))]:
  values=[(1000*(float(b['C22_min_V'])-float(a['V1_min_V'])),key(a),key(b)) for a,b in group]
  gain,x,y=min(values)
  rows.append([begin,end,typ,len(values),sum(v[0]>0 for v in values),gain,max(values)[0],*x,*y])
with open('Gains.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('De_us A_us Couples Nombre Positifs Min_mV Max_mV V1_Crel V1_ESR V1_ESL C22_Crel C22_ESR C22_ESL'.split());w.writerows(rows)
