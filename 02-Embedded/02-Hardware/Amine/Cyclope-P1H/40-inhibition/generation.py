"""Adapter le banc témoin au nouveau bloc et vérifier ses interfaces sans éditer H39."""
from pathlib import Path
import shutil,subprocess
src=Path('../39-arret')
for name in ['shunt','seuil']:
 root=Path(name)
 root.mkdir(exist_ok=True)
 shutil.copytree(src/'KiCad',root/'KiCad',dirs_exist_ok=True)
 for script in ('schema.py','placement.py'):
  s=(src/script).read_text().replace('h39/','h40/'+name+'/').replace('H39 ESSAI Q391','H40 '+name.upper()).replace('P1H-39','P1H-40')
  s=s.replace("'../","'../../").replace("'../../32-preavis')","'../../32-preavis','..')")
  if name=='seuil':
   s=s.replace("'C32298','137k'","'C25757','160k'").replace("'PILOTE DR'","'QUAL EN'")
   block="""place("U401","C702201",pkg+"SOT-23",55.88,105.41,"GND QUAL FILTRE","GND RESET_N VDD","vox")
rc("C402","C1518207","3n3",355.6,149.86,"EN GND")
rc("R401","C11702","1k",55.88,132.08,"PILOTE FILTRE")
rc("C401","C1525","100n",355.6,199.39,"FILTRE GND")
"""
   s=s.replace('R391=(16,9.7),Q391=(16,5),C391=(16,8),','R401=(16,2),U401=(16,5),C401=(18.5,2),C402=(14.5,8),')
   s=s.replace('PG bas demande','U401 temporise EN. PG bas demande')
  else:
   s=s.replace("'PILOTE DR'","'SAFE EN'")
   block="""place("Q401","C151480",pkg+"SOT-23",55.88,105.41,"INH GND EN","G S D","ixx")
"""
   s=s.replace('R391=(16,9.7),Q391=(16,5),C391=(16,8),','Q401=(16,5),')
  if script=='schema.py':
   s=s[:s.index('place("Q391"')]+block+s[s.index('out=Path'):]
   s+='\nassert [got["U401",str(i)] for i in range(1,4)]==["GND","QUAL","FILTRE"]\n' if name=='seuil' else '\nassert got["Q401","1"]=="INH"\n'
  (root/script).write_text(s)
  subprocess.run(['python3',script],cwd=root,check=True)
