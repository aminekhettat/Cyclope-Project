from pathlib import Path
import csv,re,subprocess
def lire(name):
 with open(name+'.csv') as f:return list(csv.DictReader(f,delimiter=';'))
for link in re.findall(r'\]\(([^)]+)\)',Path('README.md').read_text()):
 if not link.startswith('https://'):assert Path(link).exists(),link
assert len(lire('Thermique'))==128 and len(lire('Masse'))==9
assert len(lire('Registre'))==232 and sum(r['Fonction']=='F3' for r in lire('Registre'))==121
assert len(lire('../175-nappe/Correspondance'))==24
assert len(lire('../230-fabricabilite/Ecarts'))==96
assert '2.70381474721' in Path('../229-coincidence/Pause.txt').read_text()
assert not subprocess.check_output(['git','diff','--name-only','34b15c6','--','../227-sda'])
assert not subprocess.check_output(['git','diff','--name-only','b6ee286','--','../154-chgled','../155-serigraphie','../156-distribution/Angle'])
print('Contrôles des tables, liens et originaux terminés')
t=lire('../232-courant/Synthese')
assert len(t)==54 and len(set((r['Fab'],r['Net'],r['Port']) for r in t))==54
for n in ('J','P'):
 assert {(r['Net'],r['Port']) for r in t if r['Fab']==n}=={(r['Net'],r['Port']) for r in lire('../223-led/Trajets')}
 assert len(lire('../232-courant/Marges-'+n))==85
assert sum(r['Fab']=='J' and r['Verdict']=='Hors domaine' for r in t)==13
assert sum(float(r['Jeu_mm'])<.15 for r in lire('../230-fabricabilite/Masque'))==73
assert len(lire('../233-boucles/Boucles'))==19 and len(lire('../233-boucles/Banques'))==56
assert not subprocess.check_output(['git','diff','--name-only','34b15c6','--','../227-sda'])
c=lire('../234-partage/Commun')
assert len(c)==500 and len(lire('../234-partage/Repartition'))==200
assert all(abs(float(r['I_USB_A'])-float(r['I_S1_droite_A'])-float(r['I_S1_gauche_A']))<1e-7 for r in c)
assert len(lire('../234-partage/Seuils'))==24
q=lire('../235-coupes/Coupes')
assert len(q)==16 and sum(r['Mode']=='Active' and float(r['Marge_A'])<0 for r in q)==6
assert all(float(r['Marge_A'])<0 for r in q if r['Net']=='VBUS')
print('Contrôles H230 à H235 terminés')
