import re,csv
for path,n in [('USB',24),('Camera/P1',360)]:
 s=open(path+'.log',encoding='latin1').read()
 steps=re.findall('^\\.step (.+)',s,re.M)
 data={}
 for chunk in s.split('Measurement: ')[1:]:
  k,_,*v=chunk.splitlines()
  data[k]=[float(x.split()[1]) for x in v[:n]]
  assert len(data[k])==n
 with open(path+'.csv','w') as f:
  w=csv.writer(f,delimiter=';');w.writerow(['cas',*data]);w.writerows(zip(steps,*data.values()))
 for k,v in data.items():
  print(k,round(min(v),4),round(max(v),4),sum(x<3 for x in v) if k in ['retour','reprise','cycle','vmin','retrait','transition'] else '')
 if n==360:
  for k in ['iboot','ipic','ipre','ibat','batmin']:
   v=data[k];print(k,steps[v.index(max(v))],sum(x>.5 for x in v) if k!='batmin' else sum(x<2.9 for x in v))
