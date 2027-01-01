"""Comparer le seul périmètre du LDO, sans enlever la protection d'entrée."""
import csv,pcbnew as k
from decimal import Decimal
def read(n):
 with open(n+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={x['code']:x for x in read('catalogue')}
assert all(x['attendu']==x['lu'] and x['etat']=='InStock' for x in codes.values())
areas={x['code']:float(x['encombrement_mm2']) for x in read('occupation')}
fp=k.FootprintLoad('/usr/share/kicad/footprints/Package_TO_SOT_SMD.pretty','SOT-23-5')
fp.Reference().SetVisible(False);fp.Value().SetVisible(False)
box=fp.GetBoundingBox(False,False)
areas['C2867152']=box.GetWidth()*box.GetHeight()/1e12
pg={r['Repère']:r['LCSC'] for r in read('nomenclature')}
ref={k:v for k,v in pg.items() if k!='R106'}
ref['U153']='C2867152'
with open('budget.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('variante poses codes surface_mm2 USD_bas USD_haut'.split())
 for label,parts in [('TLV75515P',ref),('TPS74515_PG',pg)]:
  w.writerow([label,len(parts),len(set(parts.values())),round(sum(areas[c] for c in parts.values()),4),
   *[sum(Decimal(codes[c][key]) for c in parts.values()) for key in ('min_USD','max_USD')]])
