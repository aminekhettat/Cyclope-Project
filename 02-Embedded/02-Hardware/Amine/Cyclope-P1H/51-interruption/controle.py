from pathlib import Path
import sys,csv,subprocess,re,tempfile,xml.etree.ElementTree as ET
sys.path.insert(0,'../../Cyclope-P1G/05-verrou')
from resultats import lire
with tempfile.TemporaryDirectory() as d:
 p=Path(d)/'nets.xml'
 subprocess.run(['kicad-cli','sch','export','netlist','--format','kicadxml','-o',str(p),'../../Cyclope-P1E/Dossier/P1A.kicad_sch'],check=True)
 root=ET.parse(p)
 nets={n.get('name'):sorted(a.get('ref')+'.'+a.get('pin') for a in n.findall('node')) for n in root.findall('.//net')}
 with open('parite.csv','w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n')
  w.writerow(['Témoin','Réseau','Broches schéma','Broches carte','Contrôle'])
  for item in csv.reader(open('../../Cyclope-P1E/Dossier/Reseaux.csv',encoding='utf-8-sig'),delimiter=';'):
   if item[0] in ('IRQ','PWRON','VLOGIC','BTN2','BTN3'):
    actual=sorted(item[1].split())
    assert nets[item[0]]==actual
    w.writerow(['P1E',item[0],' '.join(nets[item[0]]),' '.join(actual),'Identique'])
  assert nets['unconnected-(U1-PWROK-Pad29)']==['U1.29']
for n in ('irq','bouton'):
 s=Path(n+'H51.log').read_text()
 assert 'Total elapsed time' in s and not re.search('error:|measurement .*failed|not found|singular matrix',s,re.I)
 a=lire(n+'H51',48)
 for x in a:
  e=3.6 if int(x['corner'])%2 else 3.
  h,l=(1.3,.8) if n=='bouton' else (.75*e,.25*e)
  x['marge_V']=round(min(x['hi']-h,l-x['lo']),6) if x.get('test')!='3' else ''
 with open(n+'.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=a[0],delimiter=';',lineterminator='\n')
  w.writeheader()
  w.writerows(a)
 for i in range(4):
  g=[x for x in a if int(x.get('test',x.get('load')))==i]
  print(n,i,sum(bool(x['marge_V']!='' and x['marge_V']<0) for x in g),min(x['marge_V'] for x in g),max(x.get('retour',0) for x in g),min(x['front'] for x in g))
