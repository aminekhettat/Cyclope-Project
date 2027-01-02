"""Contrôle du modèle actif sans réseau inductif local de découplage."""
import csv,hashlib
from pathlib import Path
ref=Path('../250-temoin-u3/Direct.cir').read_text()
rows=[]
for nom,changes in [('H227',[]),('V1',[]),('C22',['C22']),('V2',['C7','C8','C22'])]:
 src=Path('../248-commutation/U3'+nom+'.cir').read_text().splitlines()
 ports={s.split()[1]:s.split()[2] for s in src if s.startswith('LC')}
 assert len(ports)==11 and sum(s.startswith('K') for s in src)==39
 lines=[]
 for s in src:
  if s.startswith(('LC','K')):continue
  if s.startswith('C'):
   f=s.split();f[1]=ports[f[1]];s=' '.join(f)
  lines.append(s)
 name='Direct'+nom
 if nom=='H227':
  lines[0]='* H250 Direct - test de sensibilite sur H227'
  assert '\n'.join(lines)+'\n'==ref
  continue
 lines[0]='* H256 '+name+' - test de sensibilite sans inductances locales'
 assert len(lines)==len(ref.splitlines())
 diffs=[]
 for a,b in zip(ref.splitlines()[1:],lines[1:]):
  if a==b:continue
  k=a.split()[0];diffs.append(k)
  if k in changes:assert b==a.replace(' 50n ',' 500n ')
  else:assert a.split()[:-1]==b.split()[:-1] and b.split()[-1].startswith('Rser=')
  rows.append([name,k,a,b])
 assert sorted(diffs)==sorted(['Lsrc','LU3U4',*changes])
 p=Path(name+'.cir');data=('\n'.join(lines)+'\n').encode()
 if p.exists():assert p.read_bytes()==data
 else:p.write_bytes(data)
 print(name,hashlib.sha256(data).hexdigest())
with open('Delta.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['Cas','Element','Direct','Essai']);w.writerows(rows)
