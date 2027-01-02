from impulsions import save,csv
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
data=read('Decalages')
assert len(data)==1560
def key(r):return tuple(r[k] for k in ('Fab','Fraction','Facteur','Retard_U3_ns','Signe'))
base={key(r):r for r in data if r['Carte']=='V1'}
assert len(base)==312
summary=[]
for n in ('H227','V1','C22','C8','V2'):
 for g in ('1','10'):
  t=[r for r in data if r['Carte']==n and r['Facteur']==g]
  assert len(set(map(key,t)))==156
  for port in ['U3_mV','Radio_mV','Libre_U3_mV','Libre_radio_mV']:
   def val(r):return float(r[port])
   gains=[val(base[key(r)])-val(r) for r in t]
   w=max(t,key=val)
   zero=max(val(r) for r in t if float(r['Retard_U3_ns'])==0)
   summary.append([n,g,port,max(map(val,t)),zero,*key(w)[:2],*key(w)[3:],min(gains),max(gains),sum(a>0 for a in gains),sum(val(r)>50 for r in t)])
save('Comparaison','Carte Facteur Mesure Max_mV Max_synchrone_mV Fab Fraction Retard_U3_ns Signe Gain_min_V1_mV Gain_max_V1_mV N_progres N_sup50',summary)
print('Ecart',max(float(v) for r in data for k,v in r.items() if k.startswith('Ecart')))
print('Energie',max(float(r['Erreur_relative']) for r in read('Energie')))
