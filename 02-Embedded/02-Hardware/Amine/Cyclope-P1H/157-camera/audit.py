"""Contrôle des preuves H157 sans relance des simulateurs."""
from pathlib import Path
import csv,hashlib,json,re,ast,math
from collections import Counter
def table(path):
 with open(path+'.csv') as stream:return list(csv.DictReader(stream,delimiter=';'))
def check(r):return sorted((x['type'],sorted(i['uuid'] for i in x['items'])) for x in r['violations'])
for p in Path('.').glob('*.py'):ast.parse(p.read_text())
assert len(table('Segments'))==106 and len(table('Comparaison'))==7 and len(table('Pertes'))==168
assert len(table('Fenetre'))==144 and len(table('Fenetre_bis'))==72
assert len(table('Cadence'))==64
for mode,n in [('reference',107),('essai',0),('1016',0),('110',32)]:
 r=json.loads(Path(mode+'.json').read_text())
 assert len(r['violations'])==n and not r['unconnected_items'] and not r['schematic_parity']
 assert check(r)==check(json.loads(Path('../156-distribution/Angle-'+mode+'.json').read_text()))
assert not any(s['violations'] for s in json.loads(Path('erc.json').read_text())['sheets'])
assert Counter(v['type'] for v in json.loads(Path('Retrait030.json').read_text())['violations'])==Counter(clearance=11,hole_clearance=7)
for a in table('Comparaison'):
 assert 0<float(a['Reduction_pct'])<100 and float(a['Variation_pct'])<.37
sha=hashlib.sha256(Path('Essai/Cyclope.kicad_pcb').read_bytes()).hexdigest()
files=list(Path('Calculs').glob('*.csv'))
assert len(files)==18
for f in files:assert f.read_text().splitlines()[0]==sha
for suffix,prefix in [('',''),('_bis','bis_')]:
 data=table('Rails'+suffix)
 assert [r['Filtre_charge'] for r in data]==['True','False','True','False']
 for r in data:
  log=Path(prefix+r['Cas']+'.txt').read_text()
  assert 'Total elapsed time:' in log and not re.search('ERROR|FAIL',log,re.I)
  for key,col in [('mini','IO_min_V'),('mina','A_min_V'),('mind','D_min_V'),('sensei','ADC_IO_V')]:
   assert abs(float(re.search('^'+key+r': .*?=([-+.0-9eE]+)',log,re.M)[1])-float(r[col]))<1e-8
tests=table('Sequence')
assert len(tests)==33 and sum(t['Defaut_final']=='0' for t in tests)==1
assert all(t['Defaut_final']=='7' for t in tests if int(t['Etape_H113_invalide'])>=0)
for row in table('ChargeCPU'):
 if row['Decision'] in ('admis','reprise'):
  assert float(row['Duree_s'])>=5 and float(row['Global_pct'])+float(row['Cout_max_pct'])<70
for link in re.findall(r'\]\(([^)]+)\)',Path('README.md').read_text()):
 if not link.startswith('http'):assert Path(link).exists(),link
print('H157 : contrôles de cohérence des preuves réussis')
