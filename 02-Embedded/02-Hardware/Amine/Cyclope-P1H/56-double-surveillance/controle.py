from pathlib import Path
import sys,csv,re
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
def get(n,count):
 s=Path(n+'H56.log').read_text()
 assert 'Total elapsed time' in s and not re.search('error:|failed|not found|singular matrix',s,re.I)
 return lire(n+'H56',count)
def save(n,rows):
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0],delimiter=';',lineterminator='\n')
  w.writeheader()
  w.writerows(rows)
a=get('seuil',144)
for r in a:
 top=int(r['topology'])
 on=int(r['drive'])<4
 th=[1.12,.405,0][top]
 h=[.025,.03,0][top]
 r['marge_EN']=round(r['ven']-1.13 if on else .97-r['ven'],6)
 r['marge_superviseur']=round((r['vsense']-th*1.015*(1+h)) if on else th*.985-r['vsense'],6) if top!=2 else ''
for t in range(3):
 for d in range(6):
  g=[r for r in a if int(r['topology'])==t and int(r['drive'])==d]
  assert len(g)==8
  print(t,d,min(r['marge_EN'] for r in g),min(r['marge_superviseur'] for r in g),round(min(r['vpw'] for r in g),4))
save('seuil',a)
if not Path('dynamiqueH56.log').is_file():sys.exit(0)
b=get('dynamique',72)
for r in b:
 r['t_en_us']=round(r['ten']*1e6-5,4)
 r['t_sense_us']=round(r['tsense']*1e6-5,4)
 r['t_reprise_us']=round(r['resume']*1e6-4005,4)
 assert r['init']>.424 and r['endval']<.3789
save('dynamique',b)
for f in range(3):
 for m in range(3):
  g=[r for r in b if int(r['filtro'])==f and int(r['methodx'])==m]
  print(f,m,*[max(r[k] for r in g) for k in ('t_en_us','t_sense_us','t_reprise_us')])
c=get('rupture',96)
for r in c:
 r['qualifie_20us']=int(r['guard']<=.405*.985*.95 and r['init']>=.405*1.015*1.05)
 r['en_bas']=int(r['emin']<.97)
 assert r['endval']>.405*1.015*1.03
for f in range(3):
 for m in range(4):
  g=[r for r in c if int(r['filterx'])==f and int(r['interruption'])==m]
  print('pulse',f,m,sum(r['en_bas'] for r in g),sum(r['qualifie_20us'] for r in g))
save('rupture',c)
d=get('mr',24)
for r in d:
 v=3.6 if int(r['corner'])%2 else 3.16
 r['bas_V']=round(.25*v-r['low'],5)
 r['haut_V']=round(min(r['startval'],r['high'])-.7*v,5)
save('mr',d)
for i in range(3):
 g=[r for r in d if int(r['drive'])==i]
 print('MR',i,min(r['bas_V'] for r in g),min(r['haut_V'] for r in g),max(r['imax'] for r in g))
