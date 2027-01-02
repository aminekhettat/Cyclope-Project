"""Sensibilité si une coupure réelle de U151 coïncide avec le minimum DOVDD."""
import csv,math
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
cs=read('../245-cem/Sequence')
tests=read('Perturbations')
assert len(tests)==48 and max(float(t['Erreur_uV']) for t in tests)<50
duration=max(float(t['Hors_H_ns']) for t in tests)
rows=[]
for r in read('../245-cem/Camera'):
 if r['TX']!='0':continue
 card=r['Carte']
 c,={float(s['Cpcb_uF']) for s in cs if s['Rail']=='IO' and card in s['Carte'].split('/')}
 scale=float(r['Fraction'])
 margin=5+float(r['Garde_IO_uV'])/1000
 for bank,cap in [('C19',1 if card=='V2' else .1),('Total',c)]:
  for i in [12.8,23.6]:
   t=1000*scale*cap*max(margin,0)/i
   drop=i*duration/(1000*scale*cap)
   assert math.isclose(i*t/1000,max(margin,0)*cap*scale)
   rows.append([card,r['Fab'],scale,bank,cap*scale,i,margin,t,duration,drop,margin-drop])
assert len(rows)==72
with open('Maintien.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Carte Fab Fraction Banque Ceff_uF I_mA Marge2700_mV T2700_ns Test_ns Perte_mV Garde_finale_mV'.split());w.writerows(rows)
