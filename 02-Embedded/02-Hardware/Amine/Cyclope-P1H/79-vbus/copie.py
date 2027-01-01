"""Tester les valeurs après qualification statique avec KiCad sur copie jetable."""
from pathlib import Path
import tempfile,re,csv,json,shutil,subprocess
with open('protections.csv') as f:
 rows=[x for x in csv.DictReader(f,delimiter=';') if x['pick']=='2' and float(x['spread'])==.0035]
 assert len(rows)==2 and all(x['statique']=='True' for x in rows)
with tempfile.TemporaryDirectory() as t,open('parite.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['Contrôle','Résultat'])
 p=Path(t)/'essai'
 shutil.copytree('../../Cyclope-P1E/Dossier',p)
 for fname in ('F03.kicad_sch','P1A.kicad_pcb'):
  path=p/fname;s=path.read_text()
  for ref,old,new in [('R17','34k8','10k2'),('R18','10k','2k94')]:
   pat=r'(property "Reference" "'+ref+r'".{0,540}?property "Value" ")'+old+r' 0\.1%"'
   s,n=re.subn(pat,lambda m:m[1]+new+' 0.1%"',s,flags=re.S)
   assert n==(2 if fname.startswith('F') else 1),(ref,n)
  path.write_text(s)
 for tool,act,args in [('sch','erc',[]),('pcb','drc',['--schematic-parity','--all-track-errors'])]:
  subprocess.run(['kicad-cli',tool,act,*args,'--severity-error','--format','json','-o','test.json','P1A.kicad_'+tool],cwd=p,check=True)
  d=json.loads((p/'test.json').read_text())
  if tool=='sch':
   err=[e for sheet in d['sheets'] for e in sheet['violations']]
   assert len(err)==10 and all(e['type']=='pin_not_connected' for e in err)
   w.writerow(['ERC broches ouvertes',len(err)])
  else:
   for key in ('violations','unconnected_items','schematic_parity'):
    assert not d[key]
    w.writerow([key,len(d[key])])
