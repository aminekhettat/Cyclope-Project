from pathlib import Path
src=Path('../14-commandes/humide.cir').read_text()
s=src.replace('.step param rappel list 47k 4.7k','.step param version list 0 1\n.param rappel=if(version,330,4.7k)').replace('list .2 1k 4.7k 10k 47k','list .2 10 50 100 220 470 1k 10k')
s=s.replace('Rf pb fin 1k','Rf pb fin {if(version,22,1k)}').replace('C4 en 0 6n','C4 en 0 12n\nR41 en 0 5.1k')
s=s.replace('.save V(en)','.save V(pb) V(en)').replace('.meas tran avant','.meas tran bas FIND V(pb) AT 2.7\n.meas tran avant')
Path('film21.cir').write_text(s)
Path('contact21.cir').write_text(s.replace('if(version,22,1k)','if(version,68,1k)'))
