"""Contrôle séparé des relevés renvoyés par le programme hôte."""
import csv
def lire(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
capture=lire('Capture');obs=lire('Observations')
assert len(capture)==576 and len(obs)==1728
assert len({(r['Id'],r['Biais']) for r in obs})==1728
for r in obs:
 c=capture[int(r['Id'])]
 assert c['Id']==r['Id']
 for rail in ('SYS','IO','AV','DV'):
  assert abs(float(c[rail+'_V'])*1000-int(r[rail+'_mV']))<=5.00001
 assert min(int(r['AV_mV'])-2605,int(r['DV_mV'])-1430,int(r['SYS_mV'])-3205)>=0
 assert int(r['Video'])==(int(r['IO_mV'])>=2705)
 assert int(r['Video'])+int(r['Coupure'])==1 and int(r['Reactivation'])==0
 if int(r['Video']):assert float(c['IO_V'])>=2.7
with open('Surveillance.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Fab Biais Cas IO_sous_garde Video Video_sous_garde Coupure Sans_reprise'.split())
 for fab in ('J','P'):
  for b in ('-1','0','1'):
   rows=[(r,float(capture[int(r['Id'])]['IO_V'])<2.705) for r in obs if r['Biais']==b and capture[int(r['Id'])]['Fab']==fab]
   assert len(rows)==288
   s=[fab,b,len(rows),sum(g for r,g in rows),sum(int(r['Video']) for r,g in rows),sum(int(r['Video']) for r,g in rows if g),sum(int(r['Coupure']) for r,g in rows),sum(int(r['Coupure']) and not int(r['Reactivation']) for r,g in rows)]
   w.writerow(s);print(s)
