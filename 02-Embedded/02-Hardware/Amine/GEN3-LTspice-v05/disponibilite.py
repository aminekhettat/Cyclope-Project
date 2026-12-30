from pathlib import Path
import requests,csv,concurrent.futures,re,datetime
rows={r['code']:r for r in csv.DictReader(open('rapports/BOM.csv'),delimiter=';') if r['code']}
def check(item):
 code,r=item
 url=r['lien']
 try:
  resp=requests.get(url,timeout=12)
  t=resp.text.replace(chr(92),'')
  title=re.search('<title>(.*?) [|]',t)[1]
  assert resp.ok and r['reference'].lower()==title.lower(),title
  stock,presale=[int(re.search('"'+k+'":([0-9]+)',t)[1]) for k in ('overseasStockCount','canPresaleNumber')]
  return [code,title,stock,presale,'à confirmer' if min(stock,presale)==0 else 'valeurs positives',url]
 except Exception as e:return [code,r['reference'],'','',type(e).__name__,url]
with concurrent.futures.ThreadPoolExecutor(3) as pool,open('rapports/Disponibilite.csv','w') as f:
 w=csv.writer(f,delimiter=';')
 w.writerow(['code','référence','stock affiché','canPresaleNumber','observation','page','date'])
 for row in pool.map(check,rows.items()):w.writerow(row+[datetime.date.today().isoformat()])
