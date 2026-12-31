import csv,re
from pathlib import Path
from variante import lire,old,choix
for mode,f in [('Inter','nomenclature-inter.csv'),('Filtre','nomenclature.csv')]:
 new={r['Repère']:r for r in lire(f)}
 assert new.keys()==old.keys()
 assert set(choix)=={r for r in new if new[r]!=old[r]}
 def cuivre(p):
  return re.sub(r'(\(property "Reference" "R(?:201|205|206|208|209|210|301|302)".*?\(property "Value" )"[^"]+"',r'\1X',Path(p,'Principal.kicad_pcb').read_text(),flags=re.S)
 assert cuivre('KiCad/'+mode)==cuivre('../64-reprise/KiCad/Reserve')
 for ref in choix:
  x=new[ref]
  c=choix[ref]
  if mode=='Inter' and ref in ['R201','R205','R206']:c='R23' if ref=='R201' else 'R122'
  for k in ('Valeur','LCSC','MPN','Empreinte'):assert x[k]==old[c][k]
  assert x['Brochage']==old[ref]['Brochage']
items={}
for row in lire('../67-plages/ensemble.csv'):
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
for nom,p,i,s,b in [('64',4700,4700,1000,10000),('Inter',1500,1000,680,1500),('Filtre',1330,680,680,1500)]:
 print(nom,round(3300*(1/(p+s)+2/(i+s)+2/b),3),'mA sous 3,3 V')
