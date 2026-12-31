"""Contrôle du marquage public Product par référence. Ne constitue pas un devis."""
import csv,sys,json,datetime,re
from pathlib import Path
src=[dict(code='C71280',MPN='NCP18WF104F12RB',quantite='2'),dict(code='C109352',MPN='NCP18WF104E03RB',quantite='2')]+[dict(code=c,MPN=m,quantite=str(n)) for c,m,n in [('C3659248','LM393LVDGKR',2),('C1525','CL05B104KO5NNNC',2),('C25744','0402WGF1002TCE',4),('C25741','0402WGF1003TCE',4),('C36871','0402WGF6802TCE',2)]]
tmp=Path(sys.argv[1])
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
 w=csv.DictWriter(file,rows[0],delimiter=';');w.writeheader();w.writerows(rows)
