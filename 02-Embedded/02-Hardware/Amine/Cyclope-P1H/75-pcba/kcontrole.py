"""Rejeu sur copie temporaire du témoin P1E."""
import subprocess,shutil,tempfile,csv,json
from pathlib import Path
src=Path('../../Cyclope-P1E/Dossier')
with tempfile.TemporaryDirectory() as t, open('kicad.csv','w') as f:
 p=Path(t)/'controle';shutil.copytree(src,p)
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['Contrôle','Type','Nombre'])
 for kind,action,options in [('sch','erc',[]),('pcb','drc',['--schematic-parity','--all-track-errors'])]:
  subprocess.run(['kicad-cli',kind,action,'--severity-error','--format','json',*options,'-o','result.json','P1A.kicad_'+kind],cwd=p,check=True,capture_output=True)
  d=json.loads((p/'result.json').read_text())
  if kind=='sch':
   err=[e for sheet in d['sheets'] for e in sheet['violations']]
   assert len(err)==10 and all(e['type']=='pin_not_connected' for e in err)
   w.writerow(['ERC','pin_not_connected',len(err)])
  else:
   for key in ['violations','unconnected_items','schematic_parity']:
    w.writerow(['DRC',key,len(d[key])])
    assert not d[key]
