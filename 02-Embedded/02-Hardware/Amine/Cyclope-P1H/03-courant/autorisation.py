from pathlib import Path
import math
lim=[25.23/101**1.016,23.95/100**.977,22.98/99**.94]
print(lim)
s=Path('sourceH03.cir').read_text().replace('.step param port list 0 1 2','.param port=3').replace('* 0: isolated with default source. 1: TPS2553 ILIM tied high. 2: TPS259470 3k32','* TPS2553 ILIM 100k +/-1 percent, 500mA independently granted').replace('if(port==0,0,if(port==1,.075+.025*tol,1+.15*tol))','table(tol,-1,%.8f,0,%.8f,1,%.8f)'%tuple(lim)).replace('/.10,0,imax)','/.18,0,imax)')
Path('accordH03.cir').write_text(s)
