import csv
from impulsions import save
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
env=read('Enveloppe');d=read('Decalages')
assert len(env)==432
stats=[]
for n in ('V1','C22','V2'):
 for port in ['U3','WROOM']:
  for g in ['1','10']:
   rows=[r for r in env if r['Carte']==n and r['Port']==port and r['Facteur']==g]
   for f in (['lie'] if n=='V1' else ['lie','0.1','0.25','0.5','1']):
    cases=[r for r in rows if float(r['Fraction_1u'])==float(r['Fraction_origine'] if f=='lie' else f)]
    assert len(cases)==12
    b=max(cases,key=lambda r:float(r['Borne_mV']))
    if f=='lie':
     for r in cases:
      grid=max(float(t['Radio_mV' if port=='WROOM' else 'U3_mV']) for t in d if t['Carte']==n and t['Facteur']==g and t['Fab']==r['Fab'] and t['Signe']==r['Signe'] and t['Fraction']==r['Fraction_origine'])
      assert grid<=float(r['Borne_mV'])+1e-6
    stats.append([n,port,g,f,b['Borne_mV'],b['Temoin_mV'],b['Retard_temoin_ns'],b['Fab'],b['Fraction_origine'],b['Signe'],sum(float(t['Borne_mV'])>50 for t in cases)])
save('Sensibilite','Carte Port Facteur Derating Borne_mV Temoin_mV Retard_U3_ns Fab Fraction_origine Signe N_sup50',stats)
