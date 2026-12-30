from pathlib import Path
import csv
def lire(f):return list(csv.DictReader(open(f+'.csv',encoding='utf-8-sig'),delimiter=';'))
def save(f,s):
 with open(f+'.csv','w',encoding='utf-8-sig') as file:
  w=csv.DictWriter(file,s[0],delimiter=';');w.writeheader();w.writerows(s)
s=lire('../21-humidite/achats')
bycode={r['code']:r for r in s}
for r in s:r['lot_repere']=' '.join(n for n in r['lot_repere'].split() if not n.startswith('11-'))
for r in lire('bom-Interne'):
 if r['Repère'].startswith('J'):continue
 dst=bycode[r['LCSC']]
 assert dst['MPN']==r['MPN']
 dst['lot_repere']=(dst['lot_repere']+' 25-'+r['Repère']).strip()
for r in s:r['quantite']=len(r['lot_repere'].split())
assert sum(r['quantite'] for r in s)==174 and min(r['quantite'] for r in s)>0
save('achats',s)
tarifs=lire('../21-humidite/catalogue')
for k in ('min_USD','max_USD'):
 print(k,round(sum(float(r[k])*bycode[r['code']]['quantite'] for r in tarifs),2))
