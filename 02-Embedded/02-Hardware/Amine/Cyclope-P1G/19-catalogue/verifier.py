"""Contrôle du marquage public Product par référence. Ne constitue pas un devis."""
import csv,sys,json,datetime,re
from pathlib import Path
src=list(csv.DictReader(open('../18-integration/achats-etude.csv',encoding='utf-8-sig'),delimiter=';'))
src.append(dict(code='C337496',MPN='TCA9406DCTR',quantite='1'))
tmp=Path(sys.argv[1])
rows=[]
for r in src:
 code=r['code'];f=tmp/code;url='https://jlcpcb.com/partdetail/'+code
 x=dict(code=code,attendu=r['MPN'],par_produit=r['quantite'],fabricant='',lu='',etat='',min_USD='',max_USD='',lecture_UTC='',verdict='fiche manquante',source=url)
 rows.append(x)
 if not f.exists():continue
 s=f.read_text()
 x['lecture_UTC']=datetime.datetime.fromtimestamp(f.stat().st_mtime,datetime.timezone.utc).isoformat(timespec='seconds')
 x['verdict']='fiche non décodée'
 for obj in re.findall(r'<script[^>]+type="application/ld\+json"[^>]*>(.*?)</script>',s,re.S):
  try:p=json.loads(obj)
  except ValueError:continue
  if p.get('@type')!='Product' or p.get('sku')!=code:continue
  offers=p.get('offers') or {}
  x.update(fabricant=p['brand']['name'],lu=p['mpn'],etat=offers.get('availability','').split('/')[-1])
  x['verdict']='référence à comparer' if x['lu']!=x['attendu'] else 'catalogue' if x['etat']=='InStock' else 'disponibilité à confirmer'
  vals=[float(offers[k]) for k in ('lowPrice','highPrice') if offers.get(k) and offers.get('priceCurrency')=='USD']
  if len(vals)==2:x.update(min_USD=min(vals),max_USD=max(vals))
  break
with open('catalogue.csv','w',encoding='utf-8-sig') as file:
 w=csv.DictWriter(file,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
for r in rows:
 if r['verdict'] not in ['catalogue','fiche manquante']:print(r['code'],r['attendu'],r['lu'],r['etat'],r['verdict'])
for k in ('min_USD','max_USD'):
 val=[r for r in rows if r[k]!='' and r['verdict']=='catalogue']
 print(k,len(val),sum(int(r['par_produit']) for r in val),round(sum(int(r['par_produit'])*r[k] for r in val),2))
print('catalogue',sum(r['verdict']=='catalogue' for r in rows))
for r in src:
 if r['code']=='C840107':
  r.update(code='C337496',MPN='TCA9406DCTR',lot_repere='19-U3')
with open('achats.csv','w',encoding='utf-8-sig') as file:
 w=csv.DictWriter(file,src[0],delimiter=';');w.writeheader();w.writerows(src[:-1])
