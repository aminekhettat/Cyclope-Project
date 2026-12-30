from pathlib import Path
import csv,sys
def lire(f):return list(csv.DictReader(open(f,encoding='utf-8-sig'),delimiter=';'))
def save(f,rows):
 with open(f,'w',encoding='utf-8-sig') as file:
  w=csv.DictWriter(file,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
s=lire('../19-catalogue/achats.csv')
bycode={r['code']:r for r in s}
for label,lot in [('Flanc100','14V'),('Limite','14T')]:
 for row in lire(label+'.csv'):
  if not row['LCSC']:continue
  nom=lot+'-'+row['Repère']
  old,=[r for r in s if nom in r['lot_repere'].split()]
  code=row['LCSC']
  if code==old['code']:continue
  old['lot_repere']=' '.join(x for x in old['lot_repere'].split() if x!=nom)
  if code not in bycode:
   item=dict(old,MPN=row['MPN'],code=code,lot_repere='')
   bycode[code]=item;s.append(item)
  target=bycode[code]
  target['lot_repere']=(target['lot_repere']+' '+nom).strip()
for r in s:r['quantite']=len(r['lot_repere'].split())
assert sum(r['quantite'] for r in s)==168
save('achats.csv',s)
prev=Path('../19-catalogue/verifier.py').read_text()
exec('import datetime,re,json\nsrc=s\n'+prev[prev.index('tmp=Path'):prev.index('for r in src:\n if r')])
