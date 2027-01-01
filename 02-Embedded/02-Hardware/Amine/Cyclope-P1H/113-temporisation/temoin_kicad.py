"""Rejeu KiCad du front descendant seul sur copie de H112."""
from pathlib import Path
import tempfile,os,shutil
base=Path.cwd()
s=Path('../112-duree-confirmation/kicad.py').read_text()
for a,b in [('H112','H113R'),('h112','h113r'),('P1H-112','P1H-113R'),('V33 GND RUN D1 V33 GPIO12','V33 GND GND ARM_N V33 ARM38'),('EN_CORE D1 ARM38 V33 RUN','EN_CORE V33 ARM_N V33 RUN'),('U111 mémorise RUN par retour sur 1D.','U111 inverse ARM38. Le front descendant arme RUN.')]:
 s=s.replace(a,b)
with tempfile.TemporaryDirectory() as work:
 dst=Path(work)/'P1H'/'RC'
 dst.mkdir(parents=True)
 for folder in ('../27-logique','../29-isolation','../19-monocarte','../../Cyclope-P1G'):
  (dst/folder).symlink_to((base/folder).resolve(),target_is_directory=True)
 shutil.copy('../112-duree-confirmation/catalogue.csv',dst)
 os.chdir(dst)
 try:
  exec(compile(s,'temoin113','exec'),{})
 finally:os.chdir(base)
 shutil.copytree(dst,base/'RC',dirs_exist_ok=True)
