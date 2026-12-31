"""Relevé de consultation. Aucun panier ni commande."""
import requests,csv,datetime,time
from pathlib import Path
src=[]
extra=[['C2913202', 'ESP32-S3-WROOM-1-N16R8', 1], ['C7545129', 'ESP32-S3-PICO-1-N8R8', 1], ['C2913194', 'ESP32-S3R8', 1], ['C3013941', 'ESP32-S3-MINI-1-N4R2', 1], ['C7450310', '2450AT18D0100001E', 1], ['C17531353', '2450AT07A0100001T', 1], ['C127629', 'RFANT3216120A5T', 1], ['C293767', 'ANT3216LL00R2400A', 1], ['C2982923', 'GD25Q128EWIGR', 1], ['C190862', 'W25Q128JVPIQ', 1], ['C9010', 'X322540MPB4SI', 1], ['C45783', 'CL21A226MAQNNNE', 1], ['C1525', 'CL05B104KO5NNNC', 1], ['C17168', '0402WGF0000TCE', 1]]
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
