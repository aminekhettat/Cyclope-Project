"""Comparer les témoins historiques et la correction à excitation identique."""
import csv
def read(p):
 with open(p+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
stats=[]
for name,base,n,k,cols in [('Resultats','246-v33',180,5,('U3_mV','Radio_mV','Liaison_A')),('Decalages','247-dephasage',1560,6,('U3_mV','Radio_mV','Libre_U3_mV','Libre_radio_mV'))]:
 a,b=read('../'+base+'/'+name),read(name)
 assert len(a)==len(b)==n
 for r,s in zip(a,b):
  assert list(r.values())[:k]==list(s.values())[:k]
  if k==5:assert float(s['Rliaison_ohm'])<float(r['Rliaison_ohm'])
 for model in ('H227','V1','C22','C8','V2'):
  for speed in ('1','10'):
   pairs=[(r,s) for r,s in zip(a,b) if r['Carte']==model and list(r.values())[3]==speed]
   assert len(pairs)==n//10
   for c in cols:
    before,after=zip(*[(float(r[c]),float(s[c])) for r,s in pairs])
    stats.append([name,model,speed,c,len(pairs),max(before),max(after),max(abs(x-y) for x,y in zip(before,after)),sum(x>50 for x in before) if c.endswith('mV') else '',sum(y>50 for y in after) if c.endswith('mV') else ''])
base={tuple(list(r.values())[1:6]):float(r['Radio_mV']) for r in b if r['Carte']=='V1' and r['Facteur']=='10'}
diffs=[float(r['Radio_mV'])-base[tuple(list(r.values())[1:6])] for r in b if r['Carte']=='C22' and r['Facteur']=='10']
print(len(diffs),sum(x>0 for x in diffs),max(diffs))
assert len(read('Energie'))==120
assert max(float(r['Erreur_relative']) for r in read('Energie'))<.001
with open('Revision.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Base Carte Facteur Mesure Nombre Max_origine Max_corrige Ecart_abs_max Ancien_sup50 Corrige_sup50'.split());w.writerows(stats)
print(len(stats),max(float(r['Erreur_relative']) for r in read('Energie')))
