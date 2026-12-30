import re,csv,glob
with open('resultats.csv','w') as f:
 w=csv.writer(f,delimiter=';')
 for j,p in enumerate(sorted(glob.glob('Moy*.log'))):
  s=open(p,encoding='latin1').read()
  assert 'Total elapsed time' in s
  c=re.findall(r'^\.step cas=(\S+) batt=(\S+)',s,re.M)
  m={}
  for r in s.split('Measurement: ')[1:]:
   k,_,*v=r.splitlines()
   m[k]=[float(x.split()[1]) for x in v[:len(c)]]
  assert len(c)==(4 if 'TVS' in p else 8)
  m.setdefault('usbmin',[float("nan")]*len(c))
  if not j:w.writerow(['variante','profil','batterie_V',*m])
  for i,t in enumerate(c):w.writerow([p,*t,*[round(m[k][i],8) for k in m]])
  print(p)
  for k,v in m.items(): print(k,'%.6f %.6f'%(min(v),max(v)))
