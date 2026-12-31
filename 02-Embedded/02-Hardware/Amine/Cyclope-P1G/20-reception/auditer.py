"""Contrôle sur copie autonome des projets archivés. Conserver les ERC bloquants."""
import csv,subprocess,re,shutil,tempfile
from pathlib import Path
src=Path('..').resolve()
with tempfile.TemporaryDirectory() as dossier:
 rows=[]
 for pro in sorted(src.glob('[0-9][0-9]*-*/**/*.kicad_pro')):
  if not {'KiCad','Rappel'}.intersection(pro.relative_to(src).parts) or not any(pro.with_suffix('.kicad_'+t).exists() for t in ('sch','pcb')):continue
  if pro.parts[len(src.parts)].startswith('01-'):continue
  f=Path(dossier)/pro.relative_to(src)
  shutil.copytree(pro.parent,f.parent,dirs_exist_ok=True)
  sch,pcb=[f.with_suffix('.kicad_'+t) for t in ('sch','pcb')]
  row=dict(projet=str(pro.relative_to(src)),ERC='',DRC='',non_connectes='',parite='',resultat='contrôles passés')
  for typ,op,target in [('sch','erc',sch),('pcb','drc',pcb)]:
   if not target.is_file():continue
   path=f.with_suffix('.rpt')
   cmd=['kicad-cli',typ,op,'-o',str(path),'--exit-code-violations']
   if op=='drc':cmd+=['--all-track-errors']+(['--schematic-parity'] if sch.is_file() else [])
   p=subprocess.run(cmd+[str(target)],capture_output=True)
   assert p.returncode in (0,5),(cmd,p.stderr)
   txt=path.read_text()
   if op=='erc':row['ERC']=len(re.findall(r'^\[',txt,re.M))
   else:
    row['DRC'],row['non_connectes'],parite=map(int,re.findall(r'Found (\d+)',txt)[:3])
    if sch.is_file():row['parite']=parite
   if p.returncode:row['resultat']='à instruire'
  print(row,flush=True)
  rows.append(row)
 with open('controle.csv','w') as stream:
  w=csv.DictWriter(stream,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
