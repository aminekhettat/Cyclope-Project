from pathlib import Path
import csv,re,collections
def read(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter=';'))
bom=read('BOM.csv')
a=read('../154-chgled/BOM.csv')
assert len(a)==len(bom)==166
assert {x['Repere'] for x,y in zip(a,bom) if x!=y}=={'R26','R35','R36','R37'}
f={}
for sheet in Path('Mesure').glob('F??.kicad_sch'):
 for obj in sheet.read_text().split('(symbol(lib_id ')[1:]:
  d=dict(re.findall(r'\(property "([^"]+)" "([^"]*)"',obj.split('(instances')[0]))
  assert d['Reference'] not in f
  f[d['Reference']]=d
print(len(f),set(f)-{r['Repere'] for r in bom})
for r in bom:
 d=f[r['Repere']]
 for k,v in [('Valeur','Value'),('Fabricant_MPN','MPN'),('JLCPCB','LCSC'),('Empreinte','Footprint')]:
  assert r[k]==d[v],(r['Repere'],k,r[k],d[v])
for group in [a,bom]:
 for pop in ['CMS','DNP','PCB']:
  parts=[r for r in group if r['Pose']==pop]
  print(pop,len(parts),sum(bool(r['JLCPCB']) for r in parts),len({r['JLCPCB'] for r in parts if r['JLCPCB']}))
for r in read('ChargeCPU.csv'):
 if r['Decision'] in ['admis','reprise']:
  assert float(r['Duree_s'])>=5 and float(r['Global_pct'])+float(r['Cout_max_pct'])<70
