"""Contrôle M50 sur fiche complétée. Les justificatifs restent à contrôler par le responsable de réception."""
from parametres import lirecsv
from decimal import Decimal as D
from pathlib import Path
import csv,sys
keys='pack faisceau camera PCBA coque pince maintien joints finition thermique'.split()
targets=next(r for r in lirecsv('allocations') if r['version']=='X5.5' and r['plaque']=='compacte')
if len(sys.argv)==1:
 with open('fiche.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n')
  w.writerow(['Poste','Budget_g','Maximum_g_ou_lecture','Preuve_lot'])
  for k in keys:w.writerow([k,targets[k],'',''])
  for k in ['assemblé_gauche','assemblé_droite','incertitude']:w.writerow([k,'0.10' if k=='incertitude' else '50.00','',''])
 sys.exit()
def check(p):
 ref=lirecsv('fiche')
 with open(p,encoding='utf-8-sig') as f:rows=list(csv.DictReader(f,delimiter=';'))
 if len(rows)!=len(ref):return 'Incomplet'
 values=[]
 for r,m in zip(rows,ref):
  if any(r[k]!=m[k] for k in ('Poste','Budget_g')) or not (r['Preuve_lot'] or '').strip():return 'Incomplet'
  try:x=D(r['Maximum_g_ou_lecture'].replace(',','.'))
  except (ArithmeticError,AttributeError):return 'Incomplet'
  if not x.is_finite() or x<=0:return 'Incomplet'
  if x>D(m['Budget_g']):return 'Dépassement du budget '+m['Poste']
  values.append(x)
 u=values[-1]
 if max(sum(values[:-3]),*values[-3:-1])+u>50:return 'M50 dépassé'
 return 'Calcul conforme, preuves à contrôler'
if sys.argv[1]=='--test':
 from tempfile import TemporaryDirectory
 assert check('fiche.csv')=='Incomplet'
 with TemporaryDirectory() as t:
  for val,etat in [('49.90','Calcul conforme'),('49.91','M50 dépassé'),('NaN','Incomplet'),('0','Incomplet')]:
   with open(Path(t)/'essai.csv','w') as f:
    rows=lirecsv('fiche')
    w=csv.DictWriter(f,rows[0],delimiter=';');w.writeheader()
    for r in rows:
     r.update(Maximum_g_ou_lecture=val if r['Poste'].startswith('assemblé') else r['Budget_g'],Preuve_lot='test')
     w.writerow(r)
   assert check(Path(t)/'essai.csv').startswith(etat)
 print('5 contrôles M50 réussis')
else:
 verdict=check(sys.argv[1]);print(verdict)
 sys.exit(0 if verdict.startswith('Calcul conforme') else 1)
