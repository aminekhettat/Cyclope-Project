from pathlib import Path
import tempfile,shutil,csv,pcbnew as k
with tempfile.TemporaryDirectory() as d:
 p=Path(d)/'pcb'
 shutil.copytree('../333-angle/Correction',p)
 b=k.LoadBoard(str(p/'Cyclope.kicad_pcb'))
 pins={(f.GetReference(),a.GetNumber()):a.GetNetname() for f in b.GetFootprints() for a in f.Pads()}
with open('../117-module/comparatif.csv') as f:module=list(csv.DictReader(f,delimiter=';'))
out=[]
for r in module:
 n=int(r['module']);j=int(r['pastille_si_centre']);assert n+j==25
 func=r['fonction_attendue']
 ref={'V15':'DVDD','VIO':'DOVDD','V28':'AVDD','RESET':'RESETB'}.get(func,func)
 if func in ['PCLK','HREF','VSYNC']+['D'+str(i) for i in range(8)]:ref='A_'+func
 def pin(x):
  v=pins['J2',str(x)]
  return 'NC' if v.startswith('unconnected-') or v=='' else v
 out.append([n,j,ref,pin(j),int(ref!=pin(j)),pin(n),int(ref!=pin(n))])
with open('Orientation.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Module J2 Attendu Releve Ecart Si_droit Ecart_droit'.split());w.writerows(out)
print(len(out),sum(r[4] for r in out),sum(r[6] for r in out))
assert len(out)==24 and not any(r[4] for r in out) and sum(r[6] for r in out)==22
assert pins['J2','10']=='GND' and pins['J2','15']=='DVDD'
