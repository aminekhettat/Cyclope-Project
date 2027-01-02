"""Essais de lecture du contrôle final sur preuves jetables exclusivement."""
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import json,csv,os,shutil,errno,sys
import verification as v
def run():
 v.tests()
 assert not sys.flags.optimize
 base=Path.cwd()
 assert not json.loads(Path('test-reports/Projet.json').read_text())['violations']
 manifest=list(csv.reader(Path('Empreintes.csv').open(),delimiter=';'))
 assert all(v.digest(Path(p))==h for p,h in manifest if not p.endswith('.kicad_dru'))
 saved=[]
 with TemporaryDirectory() as tmp:
  sandbox=Path(tmp)/'H300';sandbox.mkdir()
  for name in ['Correction','test-reports']:shutil.copytree(name,sandbox/name)
  shutil.copyfile('Empreintes.csv',sandbox/'Empreintes.csv')
  project=sandbox.parent/'227-sda/Liaisons';project.mkdir(parents=True)
  shutil.copyfile(base/'../227-sda/Liaisons/Cyclope.kicad_pro',project/'Cyclope.kicad_pro')
  os.chdir(sandbox)
  original=v.digest
  digest=original
  for entry in manifest:
   if entry[0].endswith(".kicad_dru"):
    path=sandbox/".local/share/kicad/9.0/Druid-1.2.0"/Path(entry[0]).stem/entry[0]
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text("# profil fictif pour les pannes de lecture "+entry[0])
    entry[1]=original(path)
  with open("Empreintes.csv","w") as f:csv.writer(f,delimiter=";").writerows(manifest)
  try:
   with patch.dict(os.environ,HOME=str(sandbox)),patch.object(sys,'argv',['verification.py','--inventaire']):
    for name in v.modes:
     path=Path('test-reports',name+'.json');raw=path.read_bytes()
     for failure in ('absent','partiel','delai','indisponible'):
      if failure=='absent':path.unlink()
      if failure=='partiel':path.write_bytes(raw[:len(raw)//2])
      hits=[]
      def read(p):
       if p==path and failure in ('delai','indisponible'):
        hits.append(p)
        if failure=='delai':raise TimeoutError()
        raise OSError(errno.EIO,'lecture fictive')
       return digest(p)
      with patch.object(v,'digest',read):
       try:v.audit()
       except (OSError,AssertionError) as err:
        if failure=='absent':assert isinstance(err,FileNotFoundError)
        if failure=='partiel':assert isinstance(err,AssertionError) and path.stat().st_size==len(raw)//2
        if failure in ('delai','indisponible'):assert hits==[path] and isinstance(err,OSError)
        saved.append([name,failure,type(err).__name__])
       else:raise AssertionError((name,failure))
      if not path.exists() or path.read_bytes()!=raw:path.write_bytes(raw)
      assert original(path)==dict(manifest)[str(path)]
     v.audit()
    with patch.object(sys,'argv',['verification.py']):
     try:v.audit()
     except SystemExit as exc:assert exc.code==1
     else:raise AssertionError("H300 présente des écarts et doit bloquer la libération")
  finally:os.chdir(base)
 assert len(saved)==16
 for row in saved:print(*row)
 print('16 pannes détectées, 4 reprises de lecture, état de fabrication bloqué')
if __name__=='__main__':run()
