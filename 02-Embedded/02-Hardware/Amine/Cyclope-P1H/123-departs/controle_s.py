"""Contrôle du témoin S, y compris les défauts restants attendus."""
from pathlib import Path
import csv,re
from collections import Counter
def table(p):
 with open(p) as f:return list(csv.reader(f,delimiter=';'))[1:]
nets={n:int(k) for n,k,*_ in table('Reseaux.csv')}
for n in 'VREF VMID PWRON TS CC1 CC2 USB_DP USB_DM DP DM MCLK MCLK_ESP VSYS VBUS USB5 GND V33 AVDD LX1 LX2 BAT'.split():
 assert nets[n]==0,n
assert sum(nets.values())==51 and sum(bool(k) for k in nets.values())==30
assert table('Reseaux.csv')==table('essais/S.csv')
assert Counter(re.findall(r'^\[(\w+)\]',Path('drc.rpt').read_text(),re.M))=={'silk_overlap':69,'silk_over_copper':50,'unconnected_items':51}
assert len(table('BOM.csv'))==166 and len(table('Achats.csv'))==50
for _,ref,_,_,_,fp,_ in table('BOM.csv'):
 if re.fullmatch('[CR][0-9]+',ref):assert re.search('_(0402|0603|0805|1206)_',fp),ref
assert min(float(r[-1]) for r in table('Jeux.csv'))>=.3
print('Témoin S conforme aux résultats attendus, 51 ouvertures et 119 alertes de sérigraphie. Fabrication bloquée.')
