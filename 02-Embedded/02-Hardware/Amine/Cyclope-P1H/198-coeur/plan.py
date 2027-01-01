import csv
def lire(rev,h):
 with open(f'{rev}-V33-{h}.csv') as f:rows=list(csv.DictReader(f,delimiter=';'))
 assert len(rows)==6 and all(float(t['Residuel_A'])<1e-7 for t in rows)
 return {(r['Port'],c['Port']):float(r[c['Port']]) for r in rows for c in rows}
result=[]
for h in ('0.16','0.11'):
 a,b=lire(179,h),lire(198,h)
 for (i,j),r in a.items():
  result.append([h,i,j,r,b[i,j],1000*(b[i,j]-r)])
 print(h,max(abs(b[k]-a[k]) for k in a),'mOhm')
with open('Plan.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Pas_mm Mesure Injection H179_mOhm H198_mOhm Delta_uOhm'.split());w.writerows(result)
