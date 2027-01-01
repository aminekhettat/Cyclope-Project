"""Rejouer les scripts H233 sans modifier les sources ni le dossier de référence."""
from pathlib import Path
import tempfile,sys,os,shutil,runpy
orig=Path.cwd()
name=sys.argv[1]
src=orig.parent
dest=orig/'test-reports'/name
with tempfile.TemporaryDirectory(dir=os.environ['BS_SESSION_TMP']) as tmp:
 t=Path(tmp)
 for folder in ('232-courant','156-distribution','154-chgled'):
  (t/folder).symlink_to(src/folder,target_is_directory=True)
 sub=t/'227-sda/Liaisons'
 shutil.copytree(src/'227-sda/Liaisons',sub)
 if name!='H227':shutil.copyfile(orig/name/'Cyclope.kicad_pcb',sub/'Cyclope.kicad_pcb')
 path=t/'233-boucles';path.mkdir()
 for script in ('chemins','inductance','partage'):
  shutil.copyfile(src/'233-boucles'/(script+'.py'),path/(script+'.py'))
 os.chdir(path);sys.path.insert(0,str(path))
 runpy.run_path('chemins.py',run_name='__main__')
 runpy.run_path('partage.py',run_name='__main__')
 for f in path.glob('*.csv'):shutil.copyfile(f,dest/f.name)
 os.chdir(orig)
