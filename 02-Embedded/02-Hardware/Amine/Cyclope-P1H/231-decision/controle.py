from pathlib import Path
import csv,re,subprocess
def lire(name):
 with open(name+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
for link in re.findall(r'\]\(([^)]+)\)',Path('README.md').read_text()):
 if not link.startswith('https://'):assert Path(link).exists(),link
assert len(lire('Thermique'))==128 and len(lire('Masse'))==9
assert len(lire('Registre'))==221 and sum(r['Fonction']=='F3' for r in lire('Registre'))==118
assert len(lire('../175-nappe/Correspondance'))==24
assert len(lire('../230-fabricabilite/Ecarts'))==96
assert '2.70381474721' in Path('../229-coincidence/Pause.txt').read_text()
assert not subprocess.check_output(['git','diff','--name-only','34b15c6','--','../227-sda'])
assert not subprocess.check_output(['git','diff','--name-only','b6ee286','--','../154-chgled','../155-serigraphie','../156-distribution/Angle'])
print('Contrôles des tables, liens et originaux terminés')
