"""Comparer uniquement les bits dont les deux côtés du traducteur sont reliés."""
import csv
from pathlib import Path
r=list(csv.DictReader(open('bits.csv'),delimiter=';'))
def t(k):return 'table(rev,'+','.join(f'{i},'+x[k] for i,x in enumerate(r))+')'
s=Path('../12-interface/dvp.cir').read_text()
s=s.replace('.step param mhz',f'.step param rev 0 {len(r)-1} 1\n.step param mhz')
s=s.replace('Vclk cl',f'.param routeclk={{6p*({t("cpclk")}+{t("pclk")})}} routedat={{6p*({t("amont")}+{t("aval")})}}\nVclk cl')
s=s.replace('+dtclk}', '+dtclk+routeclk}').replace('+dtdata}', '+dtdata+routedat}')
Path('donnees37.cir').write_text(s)
