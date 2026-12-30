import re,csv
s=open('Essai.log',encoding='latin1').read()
assert 'Total elapsed time' in s
cases=re.findall(r'^\.step cas=(\S+) vaux=(\S+) sys=(\S+)',s,re.M)
m={}
for part in s.split('Measurement: ')[1:]:
 name,_,*values=part.splitlines()
 m[name]=[float(x.split()[1]) for x in values[:32]]
assert len(cases)==32 and len(m)==6
with open('mesures.csv','w') as f:
 w=csv.writer(f,delimiter=';')
 w.writerow(['cas','Vrtc','Vsys',*m,'EN conforme'])
 ok=[]
 for i,c in enumerate(cases):
  a,b,d,e,x,y=[v[i] for v in m.values()]
  good=max(a,d)<=.4 and min(b,e)>=1.2
  assert good==(c[0] not in ('5','6')) and x>=1.2 and y<.4
  if good:ok.append((min(b,e),max(a,d)))
  w.writerow([*c,a,b,d,e,x,y,good])
 print(len(ok),min(x for x,y in ok),max(y for x,y in ok))
