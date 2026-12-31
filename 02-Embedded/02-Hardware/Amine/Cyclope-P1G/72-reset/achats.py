import csv,re
from pathlib import Path
from variante import lire,old,config
for mode,choix in config.items():
 f='nomenclature-'+mode+'.csv'
 new={r['Repère']:r for r in lire(f)}
 assert new.keys()==old.keys()
 assert set(choix)=={r for r in new if new[r]!=old[r]}
 def cuivre(p):
  return re.sub(r'(\(property "Reference" "R(?:208|301|401)".*?\(property "Value" )"[^"]+"',r'\1X',Path(p,'Principal.kicad_pcb').read_text(),flags=re.S)
 assert cuivre('KiCad/'+mode)==cuivre('../71-rappels/KiCad/Filtre')
 for ref in choix:
  x=new[ref]
  c=choix[ref]
  for k in ('Valeur','LCSC','MPN','Empreinte'):assert x[k]==old[c][k]
  assert x['Brochage']==old[ref]['Brochage']
items={}
for row in lire('../71-rappels/ensemble.csv'):
 for ref in row['lot_repere'].split():
  assert ref not in items
  items[ref]=(row['code'],row['MPN'])
for r in new:
 if not old[r]['LCSC']:assert r.startswith('TP') or r in ('J4','J5');continue
 assert items['P-'+r]==(old[r]['LCSC'],old[r]['MPN'])
 items['P-'+r]=(new[r]['LCSC'],new[r]['MPN'])
with open('ensemble.csv','w',encoding='utf-8-sig') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['code','MPN','quantite','lot_repere'])
 for pair in sorted(set(items.values())):
  refs=sorted(r for r in items if items[r]==pair)
  w.writerow([*pair,len(refs),' '.join(refs)])
for x in lire('catalogue.csv'):
 assert x['etat']=='InStock' and x['lu']==x['attendu']
 assert list(items.values()).count((x['code'],x['lu']))==int(x['unite_comparee'])
print(len(new),'positions principales,',len(items),'positions au total,',len(set(items.values())),'références')
for nom,p,o,s in [('Filtre',4700,1500,680),('Limite',2200,1500,680),('Eco',1500,2200,1000),('Marge',1330,1500,680)]:
 ma=3300*(1/p+1/(1330+s)+2/1360+1/o+1/1500)
 print(nom,round(ma,3),'mA sous 3,3 V',round(ma*3.3,3),'mW')
