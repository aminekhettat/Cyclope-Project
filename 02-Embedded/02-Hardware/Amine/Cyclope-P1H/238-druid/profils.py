"""Tester chaque fichier séparément. Toujours conserver le projet initial."""
from pathlib import Path
import tempfile,hashlib,subprocess,sys,os,json,shutil,csv
from collections import Counter
src=Path('../227-sda/Liaisons')
druid=Path.home()/'.local/share/kicad/9.0/Druid-1.2.0'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def compare(name):
 target=Path('test-reports')/name
 target.mkdir(exist_ok=True,parents=True)
 rows=[]
 for mode in ('Projet','JLCPCB','PCBWay'):
  with tempfile.TemporaryDirectory(dir=os.environ['BS_SESSION_TMP']) as tmp:
   p=Path(tmp)/'Liaisons'
   shutil.copytree(src,p)
   pcb=p/'Cyclope.kicad_pcb'
   if name.startswith('H237-'):shutil.copyfile(Path('../237-placements')/(name[-1]+'.kicad_pcb'),pcb)
   elif name!='H227':shutil.copyfile(Path(name)/'Cyclope.kicad_pcb',pcb)
   rules=p/'Cyclope.kicad_dru'
   assert not rules.exists() and digest(p/'Cyclope.kicad_pro')==digest(src/'Cyclope.kicad_pro')
   if mode!='Projet':
    original=druid/mode/(mode+'.kicad_dru')
    assert '4 layer, 1oz outer / 0.5oz inner' in original.read_text()
    shutil.copyfile(original,rules)
   report=target/(mode+'.json')
   out=subprocess.run(['kicad-cli','pcb','drc','--format=json','--all-track-errors','--schematic-parity','--exit-code-violations','-o',str(report),str(pcb)],capture_output=True)
   print(name,mode,out.returncode,out.stderr[:350],flush=True)
   assert out.returncode in (0,5) and report.exists(),out.stdout
   j=json.loads(report.read_text())
   count=Counter(x['type'] for x in j['violations'])
   print(count,len(j['unconnected_items']),len(j['schematic_parity']),flush=True)
   rows.append([name,mode,digest(pcb),digest(rules) if rules.exists() else '',out.returncode,len(j['violations']),len(j['unconnected_items']),len(j['schematic_parity']),json.dumps(count,sort_keys=True)])
 with (target/'Profils.csv').open('w') as f:
  w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('Copie Profil SHA256_PCB SHA256_DRU Code Violations Ouverts Parite Types'.split());w.writerows(rows)
if __name__=='__main__':compare(sys.argv[1])
