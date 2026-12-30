from pathlib import Path
import csv,re
with open('Resultats.csv','w',encoding='utf-8-sig') as file:
 w=csv.writer(file,delimiter=';')
 w.writerow(['Banc','Profil','Instant_s','Coin','Avant_min_V','Pendant_max_V','Reprise_max_V','Fin_max_V'])
 for stem in ['Defaut','Temoin','Memoire']:
  s=Path(stem+'.log').read_text()
  assert 'Total elapsed time' in s
  steps=re.findall(r'^\.step profil=(\d+) instant=([.\d]+) coin=(-?\d+)',s,re.M)
  rows=[[float(r.split()[1]) for r in s.split('Measurement: '+k+'\n')[1].splitlines()[1:19]] for k in ['avant','coupe','reprise','fin']]
  assert len(steps)==18 and min(rows[0])>3 and max(rows[1])<.01
  for i,t in enumerate(steps): w.writerow([stem,*t,*[r[i] for r in rows]])
  for t0 in ['0.45','0.94']:
   print(stem,t0,[sum(x>3 for x,t in zip(row,steps) if t[1]==t0) for row in rows],s.count('ERROR:'))
s=Path('Cable.log').read_text()
assert 'Total elapsed time' in s
steps=re.findall(r'^\.step profil=(\d+) test=(\d+) coin=(-?\d+)',s,re.M)
rows=[[float(r.split()[1]) for r in s.split('Measurement: '+k+'\n')[1].splitlines()[1:19]] for k in ['depart','retour','haut']]
assert len(steps)==18
with open('Cable.csv','w',encoding='utf-8-sig') as file:
 w=csv.writer(file,delimiter=';');w.writerow(['Profil','Avec_appui','Coin','Maximum_avant_arret_V','Maximum_apres_arret_V','Maximum_EN_apres_arret_V'])
 for i,t in enumerate(steps):w.writerow([*t,*[r[i] for r in rows]])
 for t0 in ['0','1']:print(t0,[max(x for x,t in zip(row,steps) if t[1]==t0) for row in rows])
