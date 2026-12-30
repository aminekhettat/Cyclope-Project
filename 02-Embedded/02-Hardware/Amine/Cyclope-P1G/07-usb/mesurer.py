from pathlib import Path
import csv,re
source=Path('../03-puissance/reseau.py').read_text()
source=re.sub(' for label,file in .*:'," for label,file in [('BAT6','../03-puissance/KiCad'),('USB','KiCad')]:",source)
exec(source)
with open('chutes.csv') as f:
 r={(row['carte'],row['net']):float(row['mOhm_25um']) for row in csv.DictReader(f,delimiter=';')}
src=Path('../03-puissance/pointes.cir').read_text().replace('list 0 1 2 3','list 0 1').replace('Cyclope 03','Cyclope 07')
for n in ('BAT','VSYS','USB5','VBUS','V33'):
 src=re.sub(r'\.param r'+n+r'=.*','.param r'+n+'={1m*f*table(carte,0,'+str(r['BAT6',n])+',1,'+str(r['USB',n])+')}',src)
Path('bord.cir').write_text(src)
