"""Comparer le choix de phase entière aux longueurs de phase continues."""
import csv,math
from pathlib import Path
def lire(name):
 with open(name+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
releves=lire('Fenetres')
phases=lire('Phases')
assert len(releves)==6 and len(phases)==15
result=[]
for i,nom in enumerate(['io','av','dv']):
 groupe=[x for x in releves if x['Rail']==nom]
 assert [float(x['Pas_max_us']) for x in groupe]==[1,.25]
 for p in [10,25,50,100,250]:
  obs,=[x for x in phases if int(x['Rail'])==i and int(x['Pas_us'])==p]
  scores=[]
  for x in groupe:
   a,b=float(x['Chute_us']),float(x['Retour_us'])
   # Pas constant. Pour un glissement continu, la longueur de phase
   # captée est le minimum entre la durée du défaut et la période.
   score=100*max(0.,1-(b-a)/p)
   absents=sum(not any(a<instant<b for instant in range(int(a)//p*p+offset,math.ceil(b),p)) for offset in range(p))
   assert abs(score-100*absents/p)<=100/p+1e-8
   scores.extend([absents,round(score,5)])
  assert scores[2]==int(obs['Ignores_releves'])
  result.append([nom,p,*scores])
with open('Sensibilite.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Rail Periode_us Absents_1 Fraction_continue_1_pct Absents_025 Fraction_continue_025_pct'.split())
 w.writerows(result)
for r in lire('ChargeCPU'):
 if r['Decision'] in ('admis','reprise'):
  assert float(r['Duree_s'])>=5 and float(r['Global_pct'])+float(r['Cout_max_pct'])<70
