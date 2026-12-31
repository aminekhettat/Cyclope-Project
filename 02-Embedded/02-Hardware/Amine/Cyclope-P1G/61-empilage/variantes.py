"""Rejouer les dix configurations sans dupliquer les projets de production."""
from pathlib import Path
import tempfile,shutil,csv,re,subprocess
import pcbnew as k
DK={'1080':3.91,'3313':4.1,'2116':4.16,'7628':4.4}
template=Path('KiCad/Standard/Principal.kicad_pcb').read_text()
def stack(s,r):
 core=float(r['coeur_um'])/1000;ex=float(r['exterieur_um'])/1000;inter=float(r['interieur_um'])/1000
 total=round(2*ex+2*inter+3*core+.1612,5)
 t=template[template.index('(stackup'):template.index('(pad_to_mask_clearance')]
 for val,mat,h in [('.0994',r['type_exterieur'],ex),('.1088',r['type_interieur'],inter),('.13','FR4',core)]:
  pattern=re.escape('(thickness 0'+val+')')+r'\s+\(material "[^"]+"\)\s+\(epsilon_r [\d.]+\)'
  t,count=re.subn(pattern,f'(thickness {h}) (material "{mat}") (epsilon_r {DK.get(mat,4.6)})',t)
  assert count==(3 if mat=='FR4' else 2),(mat,count)
 s=s[:s.index('(setup')]+ '(setup\n'+t+s[s.index('(pad_to_mask_clearance'):]
 s=re.sub(r'\(thickness [0-9.]+\)',f'(thickness {total})',s,count=1)
 return s,total
with open('essais_kicad.csv','w') as f,tempfile.TemporaryDirectory() as td:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow('code jeu_um epaisseur_mm ERC DRC ouverts parite'.split())
 for gap,src in [(100,'../60-usb/KiCad/Couloir'),(125,'KiCad/Standard')]:
  dst=Path(td)/str(gap)
  shutil.copytree(src,dst)
  p=dst/'Principal.kicad_pcb';s=p.read_text()
  for r in csv.DictReader(open('fabricant.csv'),delimiter=';'):
   a,ep=stack(s,r);p.write_text(a)
   assert abs(k.ToMM(k.LoadBoard(str(p)).GetDesignSettings().GetBoardThickness())-ep)<1e-6
   for mode,test,ext,flags in [('sch','erc','.kicad_sch',[]),('pcb','drc','.kicad_pcb',['--schematic-parity','--all-track-errors'])]:
    report=dst/(test+'.rpt')
    subprocess.run(['kicad-cli',mode,test,'--exit-code-violations',*flags,'-o',report,p.with_suffix(ext)],check=True)
    if mode=='pcb':assert re.findall(r'Found (\d+)',report.read_text())[:3]==['0']*3
   w.writerow([r['code'],gap,ep,0,0,0,0]);f.flush()
