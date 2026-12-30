"""Contrôles croisés du placement, des achats et de la capacité de mesure."""
from base import *
import sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
a=lire('sonde28',144);save('sonde.csv',a)
for s in ('0','1','2'):
 v=[x for x in a if x['sonde']==s]
 print(s,len(v),max(x['tr'] for x in v),sum(x['tr']>300e-9 for x in v),sum(x['tr']>1e-6 for x in v))
achats=read('../26-commande/achats.csv')
for x in achats:
 if x['code']=='C882718':x.update(code='C2859949',MPN='SN74AXC8T245RJWR')
save('achats.csv',achats)
b=k.LoadBoard('KiCad/Principal.kicad_pcb')
f={item.GetReference():item for item in b.GetFootprints()}
assert len(f)==len(nomen)==157 and b.GetCopperLayerCount()==4
assert set(f)==set(nomen)
for r in ['J1','J2','J3','U4']:
 assert f[r].GetPosition()==ancien[r].GetPosition()
 assert f[r].GetOrientationDegrees()==ancien[r].GetOrientationDegrees() and f[r].GetLayer()==ancien[r].GetLayer()
for r in read('nomenclature.csv'):
 ref=r['Repère'];piece=f[ref]
 assert r['Empreinte']==piece.GetFPIDAsString()
 pads={p.GetNumber():p.GetNetname().split('/')[-1] for p in piece.Pads() if p.GetNumber()}
 origin={s.split('=')[0]:s.split('=')[1] for s in nomen[ref]['Brochage'].split()}
 for num,net in pads.items():
  n=str(int(num)%24+1) if ref in ('U301','U302') else num
  assert origin[n]==('NC' if net.startswith('unconnected-') else net),(ref,num,net)
 if r['LCSC']:
  row,=[x for x in achats if 'P-'+ref in x['lot_repere'].split()]
  assert (r['MPN'],r['LCSC'])==(row['MPN'],row['code'])
drc=Path('drc.rpt').read_text()
assert re.findall(r'Found (\d+)',drc)==['0','376','0']
assert len(list(b.GetTracks()))==0
print('Carte placée, sans pistes')
