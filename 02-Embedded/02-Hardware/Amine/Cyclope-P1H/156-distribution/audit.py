"""Contrôles des livrables sans nouvelle simulation."""
import ast,hashlib,json,math,re,subprocess
from pathlib import Path
from scenarios import rows
from depouiller import read
from collections import Counter
for f in Path('.').glob('*.py'):ast.parse(f.read_text())
assert len(rows('Identite.csv'))==10 and all(r['SHA256_H154']==r['SHA256_H155'] for r in rows('Identite.csv'))
for rev in ('H154','H155','H156','Angle'):
 def report(label):return json.loads(Path(rev+'-'+label+'.json').read_text())
 assert len(report('erc')['sheets'])>=10 and not any(s['violations'] for s in report('erc')['sheets'])
 for mode,n in [('reference',107 if rev=='Angle' else 108),('essai',0),('1016',0 if rev=='Angle' else 12)]+([('110',32)] if rev=='Angle' else []):
  d=report(mode)
  assert len(d['violations'])==n and not d['unconnected_items'] and not d['schematic_parity']
 print(rev,'ERC, DRC et parité conformes au bilan')
assert Counter(r['type'] for r in json.loads(Path('Bord.json').read_text())['violations'])==Counter(clearance=15,hole_clearance=9)
assert len(rows('Detours.csv'))==52 and len(rows('Passages.csv'))==52
assert len(rows('Angle.csv'))==12 and len(rows('Elargissements.csv'))==19
for rev in ('H155','H156'):
 assert sum(int(r[rev]) for r in rows('Vias.csv')[:-1])==319
for f in Path('KiCad').rglob('*'):
 if f.is_file() and f.suffix not in ('.kicad_pcb','.kicad_prl'):assert f.read_bytes()==(Path('Angle')/f.relative_to('KiCad')).read_bytes()
for t,n in [('Bilan',27),('Convergence',28),('Pertes',1200),('Boitier',256),('References',64),('Marges',128),('Sources',64),('Courants',1472),('Phases',136),('AMDEC',81)]:
 assert len(rows(t+'.csv'))==n,t
for r in rows('Convergence.csv'):
 assert abs(float(r['Derniere_variation_pct']))<.86 and float(r['Residuel_max_A'])<1e-8 and float(r['Bilan_mW_ecart_abs'])<1e-4
for r in rows('Courants.csv'):
 assert abs(float(r['Moy_A']))<=float(r['Eff_A'])<=float(r['Pic_abs_A']) and float(r['Periode_ms'])==200
v=read('Conversion.txt')
if Path('conversion.log').exists():assert v==read('conversion.log')
for i,r in enumerate(rows('Conversion.csv')):
 for k in v:assert abs(float(r[k])-v[k][i])<1e-7
for name in ['camera','transition','retrait','transfert']:
 src=Path(name+'.cir').read_text()
 results=rows(name.capitalize()+'.csv')
 assert len(results)==4
 for r in results:
  opt,low=r['Option'],r['Pire']
  log=Path(name+opt+low+'.txt').read_text()
  assert 'Total elapsed time:' in log and 'FAIL' not in log.upper()
  assert log.splitlines()[0]==hashlib.sha256(src.replace('\n',f'\n.param option={opt} pire={low}\n',1).encode()).hexdigest()
  for k in re.findall(r'^\.meas tran (\w+)',src,re.M):
   value=float(re.search('^'+k+r':.*?=\s*([-+.eE0-9]+)',log,re.M|re.I)[1])
   assert abs(value-float(r[k]))<1e-7
for r in rows('ChargeCPU.csv'):
 if r['Decision'] in ['admis','reprise']:
  assert float(r['Duree_s'])>=5 and float(r['Global_pct'])+float(r['Cout_max_pct'])<70
for file in ('README.md','Procede.md','Synthese.md'):
 for target in re.findall(r'\]\(([^)]+)\)',Path(file).read_text()):
  if not target.startswith('http'):assert Path(target).exists(),target
print('Contrôles des sources, courants, maillages, journaux LTspice et liens réussis')
