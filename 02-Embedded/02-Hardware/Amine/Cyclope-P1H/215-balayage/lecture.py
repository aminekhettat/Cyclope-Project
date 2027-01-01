"""Conversions successives hypothétiques. Un résultat par créneau, trois rails."""
import csv,math,hashlib
from pathlib import Path
src=Path('../169-armement')
assert (src/'Fin.txt').read_text().splitlines()[0]==hashlib.sha256((src/'Fin.cir').read_bytes()).hexdigest()
def lire(f):
 with open(src/f) as h:return list(csv.DictReader(h,delimiter=';'))
def emit(n,cols,rows):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(cols.split());w.writerows(rows)
fen=[r for r in lire('Fenetres.csv') if r['Pas_max_us']=='0.25']
assert [r['Rail'] for r in fen]==['io','av','dv']
rows=[];check=[]
for rail,r in enumerate(fen):
 a,b=float(r['Chute_us']),float(r['Retour_us'])
 for step in (2,3,5,10,20,25,50,80,83,84,100):
  for mode in ('par_voie','fin_cycle'):
   for manque in (0,1):
    # La première conversion qui tomberait dans la fenêtre est perdue si manque=1.
    period=3*step
    maxage=(1+manque)*period+(0 if mode=='par_voie' else (2-rail)*step)
    delays=[]
    for phase in range(period):
     first=phase+rail*step
     k=math.ceil((a-first)/period)
     sample=first+(k+manque)*period
     if sample<b:delays.append(sample-a+(0 if mode=='par_voie' else (2-rail)*step))
    expected=max(0,min(period,math.ceil(b)-math.ceil(a)-manque*period))
    assert len(delays)==expected
    frac=max(0.,min(1.,1+manque-(b-a)/period))
    rows.append([r['Rail'],step,mode,manque,period,maxage,int(maxage<=250),period-len(delays),len(delays),max(delays,default=None),100*frac,(b-a)/(3*(1+manque))])
 for ref in lire('Phases.csv'):
  if int(ref['Rail'])!=rail:continue
  p=int(ref['Pas_us'])
  misses=sum(all(not(a<=t<b) for t in range(int(a)//p*p+offset,math.ceil(b)+p,p)) for offset in range(p))
  assert misses==int(ref['Ignores_releves'])
  check.append([r['Rail'],p,misses])
assert len(check)==15 and len(rows)==132
emit('Recoupement','Rail Periode_us Manques',check)
emit('Balayage','Rail Creneau_us Traitement Perte Phases Age_max_us Fraicheur_OK Manques Vus Latence_max_us Phase_continue_manquee_pct Creneau_limite_us',rows)
for perte in (0,1):
 for mode in ('par_voie','fin_cycle'):
  for step in (3,5,10,50,83,100):
   s=[r for r in rows if r[1:4]==[step,mode,perte]]
   print(perte,mode,step,max(r[5] for r in s),[r[7] for r in s])
