import re,csv
s=open('Revision.log',encoding='latin1').read()
assert 'Total elapsed time' in s
cases=re.findall(r'^\.step etat=(\S+) del=(\S+) coin=(\S+)',s,re.M)
m={}
for part in s.split('Measurement: ')[1:]:
 name,_,*values=part.splitlines()
 m[name]=[float(x.split()[1]) for x in values[:32]]
assert len(cases)==32 and len(m)==10
with open('mesures.csv','w') as f:
 w=csv.writer(f,delimiter=';')
 w.writerow(['etat','delai','coin',*m])
 for i,c in enumerate(cases):w.writerow([*c,*[v[i] for v in m.values()]])
for state in '1234':
 print(state,[(k,round((min if k.startswith('on') else max)(x for x,c in zip(v,cases) if c[0]==state),4)) for k,v in m.items()])
