"""Contrôles des mesures, seuils et couverture du banc logiciel."""
import csv,math
from pathlib import Path
def read(n):
 with open(n+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
for name in ('sccbH91','finH91'):
 log=Path(name+'.log').read_text().lower()
 assert 'total elapsed time:' in log and not any(k in log for k in ('warning:', 'failed', 'error:'))
rows=read('resultats')+read('detail-fin')
assert len(rows)==len({(r['VIO'],r['rappel_ohm'],r['pF'],r['drain_ohm']) for r in rows})==240
assert all(x['seuil_ok']=='1' for x in rows)
for x in rows:
 vi,r,f,c,ron=[float(x[k]) for k in ('VIO','rappel_ohm','facteur','pF','drain_ohm')]
 rp=r*f;vh=vi-rp*1e-6;vl=vh*ron/(rp+ron)
 t=c*rp*.001*math.log((vh-vl)/(vh-.75*3.465))
 assert abs(t-float(x['tVIH_ns']))<.5
 assert bool(x['tr_ns'])==(vl<.1*vi)
assert len(read('catalogue'))==6 and all(x['attendu']==x['lu'] and x['etat']=='InStock' for x in read('catalogue'))
assert '1944 défauts' in Path('essais.txt').read_text()
assert '6 0x302c 0xc3\n65 0x3008 0x2' in Path('table.txt').read_text()
print('240 seuils vérifiés,',sum(int(r['front_ok']) for r in rows),'fronts conformes au tri,',sum(not r['tr_ns'] for r in rows),'sans passage à 10 %')
