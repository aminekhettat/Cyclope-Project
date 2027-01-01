"""Comparer H60 avec 22 ohms à R32, puis deux variantes gardant la même interface."""
import csv,pcbnew as k
from decimal import Decimal
def read(n):
 with open(n+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={x['code']:x for x in read('catalogue')}
assert len(codes)==9 and all(x['attendu']==x['lu'] and x['etat']=='InStock' for x in codes.values())
base={r['Repère']:r['Code'] for r in read('../56-double-surveillance/projections') if r['Variante']=='SYS conservé'}
for r in read('../60-autorisation/delta'):
 if r['Hypothèse']=='H60 deux fronts':base[r['Repère prévu']]=r['Code après']
assert (len(base),len(set(base.values())))==(114,48)
base['R32']='C25092'
items={r['Repère']:r['LCSC'] for r in read('nomenclature')}
areas={r['code']:float(r['encombrement_mm2']) for r in read('occupation')}
areas['C25092']=next(float(t['encombrement_mm2']) for t in read('../95-video/occupation') if t['code']=='C25092')
box=k.FootprintLoad('/usr/share/kicad/footprints/Package_TO_SOT_SMD.pretty','SOT-353_SC-70-5')
box.Reference().SetVisible(False);box.Value().SetVisible(False)
bounds=box.GetBoundingBox(False,False)
areas['C12512']=bounds.GetWidth()*bounds.GetHeight()/1e12
direct={r:base[r] for r in ('U161','C161','R32')}
common={r:x for r,x in base.items() if r not in direct}
assert not common.keys() & items.keys()
old={r['Repère']:r['LCSC'] for r in read('../95-video/nomenclature') if r['Repère'] not in ('R95','R32')}
old.update(U97='C5187176')
with open('budget.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('variante poses_bloc codes_bloc surface_mm2 USD_bas USD_haut poses_carte codes_carte'.split())
 for label,parts in [('direct',direct),('3_TXU0104_et_porte',old|direct),('LXC_TXU_et_porte',items|direct)]:
  total=common|parts
  w.writerow([label,len(parts),len(set(parts.values())),round(sum(areas[c] for c in parts.values()),4),
   *[sum(Decimal(codes[c][key]) for c in parts.values()) for key in ('min_USD','max_USD')],len(total),len(set(total.values()))])
