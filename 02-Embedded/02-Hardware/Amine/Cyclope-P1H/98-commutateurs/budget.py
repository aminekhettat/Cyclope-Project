"""Comparer le coût des deux voies à dispositifs communs et profil H60 identiques."""
import csv,pcbnew as k,xml.etree.ElementTree as ET
def read(n):
 with open(n+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={x['code']:x for x in read('catalogue')}
assert len(codes)==9 and all(x['attendu']==x['lu'] and x['etat']=='InStock' for x in codes.values())
net=ET.parse('nets.xml')
got={(u.get('ref'),u.get('pin')):n.get('name').lstrip('/') for n in net.findall('.//net') for u in n.findall('node')}
for ref,outs in [('U151',['DOVDD','AL1','GND','EN_IO']),('U152',['AVDD','AL2','GND','EN_A'])]:
 assert [got[ref,n] for n in ('A1','A2','B1','B2')]==outs
assert len(got)==27
base={r['Repère']:r['Code'] for r in read('../56-double-surveillance/projections') if r['Variante']=='SYS conservé'}
for r in read('../60-autorisation/delta'):
 if r['Hypothèse']=='H60 deux fronts':base[r['Repère prévu']]=r['Code après']
assert (len(base),len(set(base.values())))==(114,48)
items={x['Repère']:x['LCSC'] for x in read('nomenclature')}
areas={r['code']:float(r['encombrement_mm2']) for r in read('occupation')}
fp=k.FootprintLoad('/usr/share/kicad/footprints/Package_TO_SOT_SMD.pretty','SOT-23-6')
fp.Reference().SetVisible(False);fp.Value().SetVisible(False)
box=fp.GetBoundingBox(False,False)
areas['C2681320']=box.GetWidth()*box.GetHeight()/1e12
areas['C107006']=areas['C106259']=areas['C113780']=areas['C52923']
areas['C2150095']=areas['C2680319']
common={r:x for r,x in base.items() if r not in items and r not in ('C481','C482')}
direct={r:x for r,x in base.items() if r not in common}
assert len(direct)==10
with open('budget.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('part poses_bloc codes_bloc surface_mm2 USD_bas USD_haut poses_carte codes_carte'.split())
 for label,parts in [('17CT',direct),('17_330',dict(direct,C481='C107006',C482='C107006')),('17_470',dict(direct,C481='C106259',C482='C106259')),('16C',items),('16B',dict(items,U151='C2150095',U152='C2150095'))]:
  total=common|parts
  w.writerow([label,len(parts),len(set(parts.values())),round(sum(areas[c] for c in parts.values()),4),
   *[round(sum(float(codes[c][key]) for c in parts.values()),5) for key in ('min_USD','max_USD')],len(total),len(set(total.values()))])
