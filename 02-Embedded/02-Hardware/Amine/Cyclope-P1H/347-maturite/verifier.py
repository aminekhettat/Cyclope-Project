"""Contrôle d’intégrité de la revue. N’autorise aucune fabrication."""
from pathlib import Path
import csv,hashlib,json,re,subprocess
from collections import Counter
if not __debug__:raise SystemExit('Assertions requises')
dirs={j:next(Path('..').glob(str(j)+'-*')) for j in range(333,347)}
def read(j,n):
 with (dirs[j]/(n+'.csv')).open() as f:return list(csv.DictReader(f,delimiter=';'))
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,h,r):
 with open(n+'.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(h.split());w.writerows(r)
card=dirs[333]/'Correction/Cyclope.kicad_pcb'
assert digest(card)=='670fa682713199bfbe135e81fd806331648118345fcc93c8c890535fec83eff4'
assert not subprocess.check_output(['git','diff','--name-only','a9319c7','--','../227-sda','../333-angle/Correction','../333-angle/test-reports'])
for name,sha in csv.reader((dirs[333]/'Empreintes.csv').open(),delimiter=';'):
 p=dirs[333]/name
 if name.endswith('.kicad_dru'):p=Path.home()/'.local/share/kicad/9.0/Druid-1.2.0'/Path(name).stem/name
 assert digest(p)==sha,p
for m in ('ERC','Projet','JLCPCB','PCBWay'):
 r=json.loads((dirs[333]/'test-reports'/(m+'.json')).read_bytes())
 assert set(r['included_severities'])=={'error','warning'}
 if m=='ERC':
  assert len(r['sheets'])==len({s['uuid_path'] for s in r['sheets']})==11 and not any(s['violations'] for s in r['sheets'])
 else:
  assert r['unconnected_items']==r['schematic_parity']==[] and not r.get('footprint_errors')
  assert len(r['violations'])==(131 if m=='PCBWay' else 0)
counts=[]
for j,n,number in [(334,'Synthese',54),(334,'Convergence',72),(334,'Controle',94),(334,'Conditions',8),(335,'Boucles',19),(335,'Banques',56),(336,'Rails',40),(337,'Coupures',27),(338,'BOM',166),(338,'Produit',60),(339,'Sequence',12),(340,'Couplage',720),(341,'Trajets',4),(341,'Conversion',192),(342,'Trajets',27),(342,'Vol',11),(343,None,37),(344,'Demarrage',54),(344,'PlagesJ',340),(345,'Cycles',144),(345,'Cadence',288),(345,'ChargeThermique',360),(346,'Orientation',24),(346,'Protections',13),(346,'Seuils',320)]:
 f=dirs[j]/(n+'.csv' if n else '343-preuves.txt')
 actual=len(read(j,n)) if n else f.read_text().count('détecté puis reprise réussie')
 assert actual==number,(f,actual,number)
 counts.append([j,f.name,actual,digest(f)])
bom=read(338,'BOM')
assert Counter(r['Pose'] for r in bom)=={'CMS':135,'PCB':30,'DNP':1}
assert len({r['JLCPCB'] for r in bom if r['Pose']=='CMS'})==51
for case in ('Centre','Bas','Reset','Ouvert'):
 t=(dirs[339]/(case+'.txt')).read_text()
 assert t.splitlines()[0]==digest(dirs[339]/(case+'.cir')) and 'Total elapsed time:' in t
assert any(r['Contacts_isoles']=='R9.1' for r in read(337,'Coupures'))
assert all(int(r['Ecart'])==0 for r in read(346,'Orientation'))
for j in (341,342):
 assert read(j,'Sources')[0]['SHA256_PCB']==digest(card)
cpu=[]
for j in range(334,347):
 r=read(j,'ChargeCPU')
 starts=[x for x in r if x['Decision'] in ('admis','reprise')]
 assert starts and all(float(x['Duree_s'])>=5 and float(x['Global_pct'])+float(x['Cout_max_pct'])<70 for x in starts)
 assert r[-1]['Decision']=='fin 0',(j,r[-1])
 cpu.append([j,len(starts),max(float(x['Global_pct']) for x in starts),sum(x['Decision'].startswith('suspension') for x in r),sum(x['Decision'].startswith('fin ') and x['Decision']!='fin 0' for x in r)])
save('CPU','Dossier Admissions_reprises Pic_admission_pct Suspensions Echecs_historiques',cpu)
save('Rapports','Dossier Fichier Nombre SHA256',counts)
for p in [Path('README.md'),*[dirs[j]/'README.md' for j in range(334,347)]]:
 for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):
  if not link.startswith('https://'):assert (p.parent/link.split('#')[0]).exists(),(p,link)
print('Rapports',len(counts),'Carte',digest(card),'Fabrication bloquée')
