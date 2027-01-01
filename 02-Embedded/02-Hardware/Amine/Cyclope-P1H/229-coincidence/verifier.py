import csv,hashlib,re
from pathlib import Path
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
out=[]
for mode in ('repos','tx','0','250','1000'):
 a,b=[read(f'Profil-{mode}-{d}.csv') for d in (12,24)]
 assert len(a)==len(b)==7
 for u,v in zip(a,b):
  assert u['Intervalle']==v['Intervalle']
  err=abs(float(u['Garde_IO_uV'])-float(v['Garde_IO_uV']))
  assert err<1 and float(v['Garde_logique_uV'])>0
  out.append([mode,v['Intervalle'],v['Garde_IO_uV'],v['Garde_logique_uV'],v['Sous_garde_ns'],err])
 assert -5000<float(b[0]['Garde_IO_uV'])<0
with open('Synthese.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Profil Intervalle IO_uV Logique_uV Sous_garde_ns Ecart_uV'.split())
 w.writerows(out)
print('Erreur maximale',max(r[-1] for r in out))
log=Path('Pause.txt').read_text()
assert log.splitlines()[0]==hashlib.sha256(Path('Pause.cir').read_bytes()).hexdigest()
assert 'Total elapsed time:' in log
for nom,col in [('io_bas',0),('io_bref',2),('io_long',4)]:
 ref=float(re.search('^'+nom+r': .*?=([-+.0-9eE]+)',log,re.M)[1])
 val=float(out[14+col][2])
 print(nom,ref,val,1e6*(ref-2.705)-val)
 assert abs(1e6*(ref-2.705)-val)<3
