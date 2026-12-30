"""Contrôles structurels sur l'archive extraite ou le répertoire P1G."""
from pathlib import Path
import csv,re,html
g=Path(__file__).resolve().parents[1]
def read(n):
 return list(csv.DictReader((g/n).open(encoding='utf-8-sig'),delimiter=';'))
amdec,cycle,sim=[read('10-suivi/'+s+'.csv') for s in ['AMDEC','CycleV','Simulations']]
assert len(set(x['ID'] for x in amdec))==len(amdec)
assert len(cycle)==27
assert all(x['Etat']!='Clôturé' or x['Preuve_cloture'] for x in amdec)
for x in sim:
 path=g/x['Banc']
 assert path.is_file() and path.with_suffix('.cir').is_file(),path
 assert (len(re.findall(r'^\.step ',path.read_text(),re.M)) or 1)==int(x['Cas'])
for x in read('20-reception/controle.csv'):
 assert (g/x['projet']).is_file()
for p in [g/'10-suivi/index.html',g/'README.md',*g.glob('*/README.md')]:
 s=p.read_text()
 for link in re.findall(r'href="([^"]+)"|\]\(([^)]+)\)',s):
  url=html.unescape(''.join(link)).split('#')[0]
  if not url or '://' in url or url.startswith('mailto:'):continue
  assert (p.parent/url).exists(),(p,url)
print(len(amdec),'modes,',len(cycle),'obligations,',len(sim),'bancs,',sum(int(r['Cas']) for r in sim),'exécutions')
