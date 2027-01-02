"""Reconstituer les quatre témoins en changeant uniquement la résistance de liaison."""
from pathlib import Path
import csv,re,hashlib
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
def radio(p):
 r,=[d for d in read(p) if d['Port']=='radio']
 return r
def sha(x):return hashlib.sha256(x.encode()).hexdigest()
rows=[]
for k in ('H227','V1','C22','V2'):
 src=Path('../250-temoin-u3/Direct.cir' if k=='H227' else '../256-regulation/Direct'+k+'.cir')
 dest=Path('Retour'+k+'.cir')
 old=src.read_text()
 assert old.count('LU3U4 ')==1 and old.count('.meas tran ')==12
 for fab in ('J','P'):
  home=Path('../232-courant')
  g=radio((home if k=='H227' else Path('../245-cem/test-reports/V1'))/(fab+'-GND-0.14-Z.csv'))
  p=radio(home/(fab+'-V33-0.11-Z.csv'))
  assert g['Plus']=='U4.1 U4.40 U4.41' and g['Moins']=='U3.8'
  assert p['Plus']=='U3.6' and p['Moins']=='U4.2'
  # Vérification indépendante à partir de la somme des pertes Joule des couches et des tubes à 1 A.
  fwd,ret=[float(t['P_mW'])*1.1965 for t in (p,g)]
  def value(folder):
   a={float(r['Rliaison_ohm']) for r in read('../'+folder+'/Resultats.csv') if r['Carte']==k and r['Fab']==fab}
   assert len(a)==1
   return a.pop()
  r0=value('246-v33');r=value('270-retour')
  assert abs(1000*r-fwd-ret)<.00001
  if fab=='J':
   before=re.search(r'^LU3U4 .* Rser=([0-9.]+)$',old,re.M)
   assert abs(float(before[1])-r0)<1e-11
   new=old[:before.start(1)]+format(r,'.12g')+old[before.end(1):]
   assert sum(a!=b for a,b in zip(old.splitlines(),new.splitlines()))==1
   if dest.exists():assert dest.read_text()==new
   else:dest.write_text(new)
  for ma in [95,355]:
   rows.append([k,fab,ma,fwd,ret,r0*1000,r*1000,r0*ma,r*ma,(r0-r)*ma,(r0-r)*ma**2/1000,sha(old) if fab=='J' else '',sha(new) if fab=='J' else ''])
with open('Trajets.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Carte Fab mA Aller_mOhm Retour_mOhm Ancien_mOhm Corrige_mOhm Ancien_mV Corrige_mV Delta_mV Delta_mW SHA256_origine SHA256_banc'.split());w.writerows(rows)
