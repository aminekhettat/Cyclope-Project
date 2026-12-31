"""Rejeu isolé du verrou H12. Aucun fichier H12 n'est modifié."""
from pathlib import Path
import tempfile,shutil,subprocess,csv,sys
src=Path('../12-verrou').resolve()
here=Path.cwd()
rows=[]
for variant,code in [('T','C7272'),('S','C33724'),('R','C53437')]:
 with tempfile.TemporaryDirectory() as temp:
  root=Path(temp)/'Amine'
  parent=root/'Cyclope-P1H'
  work=parent/'essai'
  work.mkdir(parents=True)
  for n in ('02-axp','05-comparaison','07-conversion','08-verrou','12-verrou'):
   (parent/n).mkdir()
   shutil.copy(src.parent/n/'catalogue.csv',parent/n)
  script=root/'Cyclope-P1G/108-contraintes'
  script.mkdir(parents=True)
  shutil.copy('../../Cyclope-P1G/108-contraintes/verifier.py',script)
  shutil.copytree(src/'KiCad',work/'KiCad')
  shutil.copy('catalogue.csv',work)
  for name in ('schema.py','placement.py'):
   s=(src/name).read_text().replace("'../08-verrou','.'","'../08-verrou','../12-verrou','.'").replace("'C7272'",repr(code))
   (work/name).write_text(s)
   result=subprocess.run([sys.executable,'-B',name],cwd=work,capture_output=True,text=True)
   if result.returncode:raise RuntimeError(result.stdout+result.stderr)
  print(variant,result.stdout.splitlines()[0:6])
  for f in ('drc.rpt','drc-020.rpt','erc.rpt'):
   shutil.copy(work/f,variant+'-'+f)
  bom=list(csv.DictReader(open(work/'nomenclature.csv'),delimiter=';'))
  u=next(r for r in bom if r['Repère']=='U81')
  assert len(bom)==17 and u['LCSC']==code and u['MPN']=='MAX811'+variant+'EUS+T'
  rows.append([variant,code,u['MPN'],u['Empreinte'],len(bom),(work/'drc.rpt').read_text().count('[unconnected_items]'),(work/'drc-020.rpt').read_text().count('[clearance]')])
with open('variants.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('grade code MPN boitier pieces liaisons_absentes ecarts_020'.split());w.writerows(rows)
