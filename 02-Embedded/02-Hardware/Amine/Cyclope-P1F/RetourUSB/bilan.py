import re,csv
for name in ['Retour','Partielle','Faible']:
 s=open(name+'.log').read()
 assert 'Total elapsed time' in s
 a=re.findall(r'^\.step profil=(\S+) verrou=(\S+) initial=(\S+)',s,re.M)
 m={}
 for p in s.split('Measurement: ')[1:]:
  k,_,*v=p.splitlines()
  m[k]=[float(x.split()[1]) for x in v[:12]]
 print(name,{k:(min(v),max(v)) for k,v in m.items()});print(m['retour'],m['charge'])
 with open(name+'.csv','w') as f:
  w=csv.writer(f,delimiter=';');w.writerow(['profil','verrou','initial',*m]);w.writerows([*r,*x] for r,x in zip(a,zip(*m.values())))
