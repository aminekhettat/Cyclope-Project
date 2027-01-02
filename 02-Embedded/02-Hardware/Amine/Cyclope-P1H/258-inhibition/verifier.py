import csv
with open('Coupure.csv') as f:raw=list(csv.DictReader(f,delimiter=';'))
d={(r['Carte'],r['Fab'],int(r['Div']),int(r['Roff_ohm']),int(r['Duree_ns'])):r for r in raw}
assert len(d)==len(raw)==108
checks=[];summary=[]
for card in ['H227','V1','V2']:
 for fab in ['J','P']:
  data=[]
  for t in [0,5,14,25,50,100]:
   a,b,c=[d[card,fab,div,off,t] for div,off in [(24,10000),(12,10000),(12,1000)]]
   assert all(int(x['Phases'])==24 for x in (a,b,c))
   assert len({x['Sous2700'] for x in (a,b,c)})==1
   def err(x,y):
    return max(1000*abs(float(x[k])-float(y[k])) for k in ('Pire_IO_mV','Meilleur_IO_mV','Pire_logique_mV'))
   checks.append([card,fab,t,err(a,b),err(b,c),a['Sous2700']])
   data.append(float(a['Pire_IO_mV']))
  assert all(x>y for x,y in zip(data,data[1:]))
  summary.append([card,fab,*data])
print(max(r[3] for r in checks),max(r[4] for r in checks))
for name,h,rows in [('Ecarts','Carte Fab ns Pas_uV Roff_uV Sous2700',checks),('Synthese','Carte Fab T0_mV T5_mV T14_mV T25_mV T50_mV T100_mV',summary)]:
 with open(name+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(rows)
