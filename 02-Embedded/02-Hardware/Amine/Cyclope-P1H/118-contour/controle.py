from pathlib import Path
import re,csv
from contour import addition
for n,dr in zip(('droit','local','avance','court','axe13','axe14','axe15','axe16','axe16.5'),(3,2,2,2,0,0,20,42,51),strict=True):
 a=Path(n+'.rpt').read_text()
 counts=list(map(int,re.findall(r'Found (\d+)',a)))
 assert counts==[dr,235 if dr<=3 else 234,0]
 print(n,*counts)
a=Path('erc.rpt').read_text()
assert a.count('Symbol U1 Pin')==10 and a.count('[pin_not_connected]')==10
for x in [12.5,13,14]:
 area=addition(x)
 print(x,round(area,4),round(area*((1-.06825)*1.85+.06825*8.96)/1000,5),round((area+.4*2.1)*((1.1-.12)*1.95+.12*8.96)/1000,5))
for n in ('Integration','Cyclope-P1','Acces'):
 with open(n+'.csv') as stream:
  rows=list(csv.DictReader(stream,delimiter=';'))
  for k in sorted({q['mobile'] for q in rows}):
   print(n,k,sorted((float(q['jeu_mm']),q['obstacle']) for q in rows if q['mobile']==k)[:4])
def pins(s):return re.findall(r'Symbol U1 Pin .*',s)
assert pins(a)==pins(Path('../01-faisabilite/erc.rpt').read_text())
for file in ('Integration','Cyclope-P1','Acces'):
 with open(file+'.csv') as stream:
  g={(q['mobile'],q['obstacle']):float(q['jeu_mm']) for q in csv.DictReader(stream,delimiter=';')}
 if file!='Acces':
  assert g['J2','U4 antenne']>3 and g['J2','Flanc.001']==1.1 and g['J2','CAM1 contacts']==-.05
 else:assert g['Levier','CAM1 contacts']==.15 and g['J2','J3 hypothèse']==3.35
