"""Ne changer que la tension imposée des deux ALDO au même coin chaud."""
from pathlib import Path
for name in ['normal','ouvert','perteio','perteav','pertecore','sansqod']:
 t=Path(name+'.cir').read_text()
 assert t.count('reg=if(nominal,2.8,2.716)')==1
 t=t.replace('reg=if(nominal,2.8,2.716)','reg=2.8').replace('H160 ','H160 centre ')
 f=Path('c'+name+'.cir')
 if f.exists():assert f.read_text()==t
 else:f.write_text(t)
