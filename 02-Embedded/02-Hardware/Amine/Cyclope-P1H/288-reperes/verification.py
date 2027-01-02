"""Contrôle bloquant des quatre rapports. Une preuve absente ou obsolète est refusée."""
from pathlib import Path
import copy,csv,hashlib,json,sys
from collections import Counter
modes=('ERC','Projet','JLCPCB','PCBWay')
def valid(batch):
 if set(batch)!=set(modes):return False
 for mode,r in batch.items():
  if not isinstance(r,dict) or set(r.get('included_severities',[]))!={'error','warning'}:return False
  if mode=='ERC':
   sheets=r.get('sheets',[])
   if len(sheets)!=11 or len({s['uuid_path'] for s in sheets})!=11 or any(s.get('violations')!=[] for s in sheets):return False
  elif r.get('source')!='Cyclope.kicad_pcb' or any(r.get(k)!=[] for k in ('violations','unconnected_items','schematic_parity')) or r.get('footprint_errors'):return False
 return True
def tests():
 good={m:dict(source='Cyclope.kicad_pcb',included_severities=['error','warning'],violations=[],unconnected_items=[],schematic_parity=[]) for m in modes}
 good['ERC']['sheets']=[dict(uuid_path=str(j),violations=[]) for j in range(11)]
 cases=0
 for m in modes:
  for key in ['profil','warning']+(['feuille','doublon','defaut'] if m=='ERC' else ['violations','unconnected_items','schematic_parity','footprint_errors','source']):
   a=copy.deepcopy(good);r=a[m]
   if key=='profil':del a[m]
   elif key=='warning':r['included_severities'].pop()
   elif key=='feuille':r['sheets'].pop()
   elif key=='doublon':r['sheets'][2]=r['sheets'][1]
   elif key=='defaut':r['sheets'][0]['violations']=[{}]
   elif key=='source':r['source']='autre'
   else:r[key]=[{}]
   assert not valid(a) and valid(good),(m,key)
   cases+=1
 assert cases==26
 print(cases,'défauts injectés refusés et retours au succès')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def audit():
 d=Path('Correction');r=Path('test-reports')
 project=d/'Cyclope.kicad_pro'
 assert digest(project)==digest(Path('../227-sda/Liaisons/Cyclope.kicad_pro'))
 files=sorted(p for p in d.rglob('*') if p.is_file() and p.suffix!='.kicad_prl')
 reports={m:r/(m+'.json') for m in modes}
 rules=[Path.home()/'.local/share/kicad/9.0/Druid-1.2.0'/m/(m+'.kicad_dru') for m in modes[2:]]
 table=[(str(p) if not p.is_absolute() else p.name,digest(p)) for p in files+list(reports.values())+rules]
 manifest=Path('Empreintes.csv')
 if '--inscrire' in sys.argv:
  assert min(p.stat().st_mtime for p in reports.values())>=max(p.stat().st_mtime for p in files)
  with manifest.open('x') as f:csv.writer(f,delimiter=';',lineterminator='\n').writerows(table)
 assert list(csv.reader(manifest.open(),delimiter=';'))==[list(a) for a in table]
 data={m:json.loads(p.read_bytes()) for m,p in reports.items()}
 assert len({digest(p) for p in reports.values()})==4
 assert len(data['ERC']['sheets'])==11 and not any(s['violations'] for s in data['ERC']['sheets'])
 for m in modes[1:]:
  a=data[m]
  assert not a['unconnected_items'] and not a['schematic_parity']
  print(m,len(a['violations']),Counter(v['type'] for v in a['violations']))
 if not valid(data):
  print('Fabrication bloquée')
  if '--inventaire' not in sys.argv:sys.exit(1)
if __name__=='__main__':
 tests()
 if '--test' not in sys.argv:audit()
