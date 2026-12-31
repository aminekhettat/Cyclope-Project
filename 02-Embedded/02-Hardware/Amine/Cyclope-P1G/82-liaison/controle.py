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
a=audit('Marge/Principal')
src=Path('../80-effacement/KiCad')
b=audit('Protege')
def pad(board,ref,back):
 r,_,n=ref.partition('.')
 p=board.FindFootprintByReference(r).FindPadByNumber(n or '1')
 assert p.IsOnLayer(k.B_Cu if back else k.F_Cu)
 assert p.IsOnLayer(k.B_Mask if back else k.F_Mask)
 x,y=k.ToMM(p.GetPosition())
 return p.GetNetname().split('/')[-1],x,y
axes={}
for r in csv.DictReader(open('axes.csv'),delimiter=';'):
 axes.setdefault(int(r['pin']),[]).append(tuple(float(r[k]) for k in 'xyz'))
assert set(axes)==set(range(1,7))
with open('liaisons.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n');w.writerow(['départ','signal','arrivée','réseau','x1','z1','x2','z2'])
 for i,net in enumerate('SYS GND MR_N PB RUN_EN ARM'.split(),1):
  p='J4.'+str(i);q='J1.'+str(i)
  n,x,y=pad(a,p,True)
  m,u,v=pad(b,q,False)
  assert n==net and m==('EN' if i==5 else n)
  t=axes[i]
  assert math.dist((x-70,70-y),t[0][::2])<.001
  assert math.dist((u-45,v-91.4),t[-1][::2])<.001
  w.writerow([p,n,q,m,*t[0][::2],*t[-1][::2]])
for board,ref,value in [(a,'C41','10n'),(a,'R41','5k1'),(b,'C4','10n'),(b,'R9','5k1'),(b,'R7','1k'),(b,'R25','10k'),(b,'C12','2u2')]:
 assert board.FindFootprintByReference(ref).GetValue()==value,ref
