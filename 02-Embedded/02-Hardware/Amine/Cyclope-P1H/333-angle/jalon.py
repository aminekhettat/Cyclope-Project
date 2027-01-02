"""Contrôle du jalon géométrique demandé pour la seule cible JLCPCB."""
from verification import Path,json,sys,digest,tests,audit
from collections import Counter
if not __debug__:raise SystemExit('Exécution avec assertions requise')
tests()
sys.argv=[sys.argv[0],'--inventaire']
audit()
p=Path('test-reports')
reports={k:json.loads((p/(k+'.json')).read_bytes()) for k in ('ERC','Projet','JLCPCB','PCBWay')}
for k,r in reports.items():
 assert set(r['included_severities'])=={'error','warning'}
 if k=='ERC':
  assert r['source']=='Cyclope.kicad_sch'
  assert len({s['uuid_path'] for s in r['sheets']})==11
 else:
  assert r['source']=='Cyclope.kicad_pcb'
  assert not r['unconnected_items'] and not r['schematic_parity']
  if k!='PCBWay':assert not r['violations'] and not r.get('footprint_errors')
print('Carte SHA256',digest(Path('Correction/Cyclope.kicad_pcb')))
print('Jalon géométrique JLCPCB atteint. PCBWay informatif. Fabrication non autorisée.')
