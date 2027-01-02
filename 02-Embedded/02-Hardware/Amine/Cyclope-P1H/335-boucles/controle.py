import csv,math,re,subprocess
from pathlib import Path
def read(n):
 with open(n+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
b=read('Boucles')
assert len(b)==19 and len(read('Fronts'))==76
assert max(float(r['Ecart_pct']) for r in b)<.1
assert len(read('Banques'))==56
assert all(abs(float(r['Coefficient']))<=1+1e-8 for r in read('Mutuelles'))
for r in read('Banques'):
 assert float(r['Pic_mV'])>0
 assert abs(float(r['Pic_mV'])+float(r['Marge_mV'])-float(r['Budget_mV']))<1e-6
for r in read('ChargeCPU'):
 if r['Decision'] in ('admis','reprise'):assert float(r['Duree_s'])>=5 and float(r['Global_pct'])+float(r['Cout_max_pct'])<70
L=float(next(t for t in b if t['Element']=='L1')['Lfin_nH'])
with open('Bobine.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('L1_nH V_bobine Pente_A_us Lparasite_nH Induit_mV'.split())
 for value in [470,376]:
  for v in [3.3,4.4]:
   w.writerow([value,v,1000*v/value,L,1000*v*L/value])
for link in re.findall(r'\]\(([^)]+)\)',Path('README.md').read_text()):
 if not link.startswith('https://'):assert Path(link).exists(),link
assert not subprocess.check_output(['git','diff','--name-only','34b15c6','--','../227-sda'])
print('Contrôles des boucles terminés')
