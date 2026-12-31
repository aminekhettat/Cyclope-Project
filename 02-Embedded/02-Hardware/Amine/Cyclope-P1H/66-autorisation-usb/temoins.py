"""Lecture seule des réseaux P1E et estimation comparative au périmètre H60."""
import csv,pcbnew as k
from decimal import Decimal
def table(p):
 with open(p+'.csv',encoding='utf-8-sig') as f:return list(csv.DictReader(f,delimiter=';'))
b=k.LoadBoard('../../Cyclope-P1E/Dossier/P1A.kicad_pcb')
nets={'R1':['CC1','GND'],'R2':['CC2','GND'],'R3':['ILIM','GND'],'R4':['USB5','UV'],'R16':['UV','GND'],'R17':['USB5','OV'],'R18':['OV','GND'],'C36':['USB5','GND'],'C37':['DVDT','GND']}
with open('temoin.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['Repère','Valeur','Broches'])
 for name in [*nets,'U2']:
  fp=b.FindFootprintByReference(name)
  p={int(x.GetNumber()):x.GetNetname() for x in fp.Pads()}
  if name=='U2':assert [p[i] for i in [1,2,5,6,7,9]]==['UV','OV','USB5','VBUS','DVDT','ILIM']
  else:assert [p[1],p[2]]==nets[name]
  w.writerow([name,fp.GetValue(),' '.join(str(i)+'='+p[i] for i in sorted(p))])
base={r['Repère']:r['Code'] for r in table('../56-double-surveillance/projections') if r['Variante']=='SYS conservé'}
base.update({r['Repère prévu']:r['Code après'] for r in table('../60-autorisation/delta') if r['Hypothèse']=='H60 deux fronts'})
codes={x['code']:x for p in ['../54-configurations','../56-double-surveillance','../60-autorisation','.'] for x in table(p+'/catalogue')}
assert len(base)==114 and len(set(base.values()))==48
# Identifiants provisoires, aucune carte créée
cfg=dict(base,U661='C2836598',U662='C404027',U663='C55266',Q661='C24120',R661='C25799',R662='C25744',R663='C25744',R664='C36871',
 C661='C52923',C662='C52923',C663='C1525',C664='C1525')
for ref in ('R1','R2'):del cfg[ref]
with open('budget.csv','w') as f,open('delta.csv','w') as g:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 z=csv.writer(g,delimiter=';',lineterminator='\n')
 w.writerow(['Variante','Poses','Codes','min_USD','max_USD'])
 z.writerow(['Repère envisagé','Avant','Après','MPN après'])
 for label,items in [('H60',base),('H66 détection et limitation seules',cfg),('H66 filtre 220 nF',dict(cfg,R665='C25744',C665='C326836')),('H66 filtre et arrêt sur défaut',dict(cfg,R665='C25744',C665='C326836',U663='C111738'))]:
  assert all(codes[c]['etat']=='InStock' and codes[c]['lu']==codes[c]['attendu'] for c in items.values())
  w.writerow([label,len(items),len(set(items.values())),*[sum(Decimal(codes[c][q+'_USD']) for c in items.values()) for q in ['min','max']]])
 for r in sorted(set(base)|set(cfg)):
  if base.get(r)!=cfg.get(r):z.writerow([r,base.get(r,''),cfg.get(r,''),codes[cfg[r]]['lu'] if r in cfg else ''])
