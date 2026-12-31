set -eu
python3 generer.py
python3 controle.py > bilan.txt
python3 rearmement.py > bilan_reset.txt
python3 reprise.py > bilan_reprise.txt
python3 sequence.py > bilan_sequence.txt
python3 cout.py
python3 controle.py --perte > bilan_perte.txt
python3 controle.py --couplage > bilan_couplage.txt
if [ "$#" -gt 0 ]; then
  python3 formes.py "$1" > bilan_formes.txt
fi
python3 - <<'PY'
import csv,xml.etree.ElementTree as ET
from pathlib import Path
assert Path('bilan.txt').read_text().endswith('Cas LTspice 812\n')
assert len(list(csv.DictReader(open('couplage.csv'),delimiter=';')))==288
assert len(list(csv.DictReader(open('formes.csv'),delimiter=';')))==1522
ET.parse('demarrage.svg')
with open('kicad.csv') as f: rows=list(csv.DictReader(f,delimiter=';'))
assert len(rows)==24
for r in rows:
    assert [r['1'],r['2']]==dict(R9=['V33','FB'],R10=['FB','GND'],R11=['PG','V33'],C12=['ESP_EN','GND'])[r['repère']]
    name=r['variante']
    assert 'Found 0 DRC violations' in Path(name+'-drc.rpt').read_text()
    assert Path(name+'-erc.rpt').read_text().count('[pin_not_connected]')==10
print('812 cas, 6 copies KiCad, graphique et séries contrôlés')
PY
