import csv,pcbnew as k,subprocess,re,math
from pathlib import Path
src=Path('../77-parasites/KiCad')
def audit(nom):
 p=src/nom
 for typ,cmd,opts in [('sch','erc',[]),('pcb','drc',['--schematic-parity','--all-track-errors'])]:
  rpt=Path(p.name+'-'+cmd+'.rpt')
  subprocess.run(['kicad-cli',typ,cmd,'--exit-code-violations',*opts,'-o',rpt,p.with_suffix('.kicad_'+typ)],check=True)
  rpt.write_text(rpt.read_text().replace(str(Path.cwd()),'.'))
 return k.LoadBoard(str(p.with_suffix('.kicad_pcb')))
a=audit('Marge/Principal');b=audit('Touches')
def pad(board,ref,back):
 r,_,n=ref.partition('.')
 p=board.FindFootprintByReference(r).FindPadByNumber(n or '1')
 assert p.IsOnLayer(k.B_Cu if back else k.F_Cu)
 assert p.IsOnLayer(k.B_Mask if back else k.F_Mask)
 x,y=k.ToMM(p.GetPosition())
 return p.GetNetname().split('/')[-1],x,y
axes={}
for r in csv.DictReader(open('axes.csv'),delimiter=';'):
 axes.setdefault((r['principale'],r['touche']),[]).append(tuple(float(r[k]) for k in 'xyz'))
nets={'J11':'V33','J12':'GND','J13':'WDI','J14':'MR_N',**{'J1.'+str(i):n for i,n in enumerate(('PB','GND','BTN2','GND','BTN3','GND'),1)}}
assert len(axes)==len(nets)==10
with open('liaisons.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['depuis','vers','signal','axe_mm','face_principale','face_touches'])
 for (tp,j),pts in axes.items():
  key=j.startswith('J1.')
  n,x,y=pad(a,tp,tp!='TP46')
  m,u,v=pad(b,j,not key)
  assert n==m==nets[j] and (not key or tp=='J5.'+j[-1])
  assert math.dist((x-70,70-y),(pts[0][0],pts[0][2]))<.001
  assert math.dist((u-45,84-v),pts[-1][:2])<.001
  w.writerow([tp,j,n,round(sum(math.dist(p,q) for p,q in zip(pts,pts[1:])),3),'F' if tp=='TP46' else 'B','F' if key else 'B'])
