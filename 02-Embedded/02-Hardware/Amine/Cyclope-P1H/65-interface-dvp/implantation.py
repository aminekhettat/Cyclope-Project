"""Contrôle d'empreintes et coût additionnel, sans création d'une carte."""
import csv,pcbnew as k
from decimal import Decimal
def table(p):
 with open(p+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
codes={r['code']:r for x in ('../54-configurations','.') for r in table(x+'/catalogue')}
data=[('C2938871','Package_SO','TSSOP-14_4.4x5mm_P0.65mm',14),('C1525','Capacitor_SMD','C_0402_1005Metric',2),('C52923','Capacitor_SMD','C_0402_1005Metric',2),('C25744','Resistor_SMD','R_0402_1005Metric',2),('C25118','Resistor_SMD','R_0402_1005Metric',2),('C55183','Resistor_SMD','R_Array_Convex_4x0402',8)]
areas={}
with open('empreintes.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Code Hypothèse Pastilles Longueur_mm Largeur_mm Rectangle_mm2'.split())
 for code,lib,name,num in data:
  fp=k.FootprintLoad('/usr/share/kicad/footprints/'+lib+'.pretty',name)
  assert {int(x.GetNumber()) for x in fp.Pads()}==set(range(1,num+1))
  pts=[k.ToMM(p) for x in fp.GraphicalItems() if x.GetLayer()==k.F_CrtYd for p in (x.GetStart(),x.GetEnd())]
  l,h=[max(a)-min(a) for a in zip(*pts)]
  areas[code]=l*h
  w.writerow([code,name,num,l,h,round(l*h,4)])
base=table('../60-autorisation/budget')[-1]
assert base['Hypothèse']=='H60 deux fronts'
with open('budget.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('Variante Poses Codes Ajout_mm2 min_USD max_USD'.split())
 for label,extra in [('H60',{}),('PW sans amortissement',{}),('PW discrets',{'C25118':11}),('PW réseaux',{'C55183':3}),('PW réseaux ALDO3',{'C55183':3,'C52923':1})]:
  items={} if label=='H60' else {'C2938871':3,'C1525':6,'C25744':1,**extra}
  assert all(codes[c]['etat']=='InStock' and codes[c]['lu']==codes[c]['attendu'] for c in items)
  w.writerow([label,114+sum(items.values()),48+len(set(items)-{'C1525','C25744','C52923'}),round(sum(areas[c]*q for c,q in items.items()),3),*[Decimal(base['USD '+v])+sum(Decimal(codes[c][v+'_USD'])*q for c,q in items.items()) for v in ('min','max')]])
