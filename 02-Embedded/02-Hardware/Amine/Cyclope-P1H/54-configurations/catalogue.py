"""Relevé de consultation. Aucun panier ni commande."""
import requests,csv,datetime,time
from pathlib import Path
from collections import Counter
with open('../51-interruption/pieces.csv') as f:
 parts={r['Repère']:(r['Code'],r['MPN']) for r in csv.DictReader(f,delimiter=';') if r['Piste']=='IRQ_PWROK'}
assert parts.pop('R33')[0]=='C17168'
parts['R21']=('C25900','0402WGF4701TCE')
parts['R34']=('C11702','0402WGF1001TCE')
with open('projection.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow(['Repère','Code','MPN'])
 for r,(code,mpn) in sorted(parts.items()):w.writerow([r,code,mpn])
src=[]
extra=[[code,mpn,q] for (code,mpn),q in Counter(parts.values()).items()]
assert len({r[0] for r in extra})==len(extra)
import sys,json,re
tmp=Path(sys.argv[1]);tmp.mkdir(exist_ok=True,parents=True)
src=[dict(code=c,MPN=m,quantite=q) for c,m,q,*_ in src+extra]
for row in src:
 code=row['code'];f=tmp/code
 if not f.exists():
  try:
   response=requests.get('https://jlcpcb.com/partdetail/'+code,timeout=12)
   if response.ok:f.write_bytes(response.content)
  except requests.RequestException:pass
  time.sleep(.5)
rows=[]
for r in src:
 code=r['code'];f=tmp/code;url='https://jlcpcb.com/partdetail/'+code
 x=dict(code=code,attendu=r['MPN'],unite_comparee=r['quantite'],fabricant='',lu='',etat='',min_USD='',max_USD='',lecture_UTC='',verdict='fiche manquante',source=url)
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
 w=csv.DictWriter(file,rows[0],delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
