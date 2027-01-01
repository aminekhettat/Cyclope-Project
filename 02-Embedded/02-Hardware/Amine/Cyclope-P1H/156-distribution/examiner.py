"""Recherche par identifiants KiCad des écarts déplacés ou ajoutés."""
from couloir import *
def changeset(path):
 return {tuple(sorted(i['uuid'] for i in v['items'])):v for v in json.loads(path.read_text())['violations']}
def review(folder,pitch):
 pcb=folder/'Cyclope.kicad_pcb'
 b=k.LoadBoard(str(pcb));adjust(b,pitch);k.SaveBoard(str(pcb),b)
 path=folder/'drc.json'
 print(drc(pcb,path),flush=True)
 a=changeset(Path('H156-reference.json'));c=changeset(path)
 for key in sorted(set(a)^set(c)):
  print('ajout' if key in c else 'retrait',c.get(key,a.get(key)))
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as d:
  folder=Path(d)/'pcb'
  shutil.copytree('KiCad',folder)
  review(folder,.212)
