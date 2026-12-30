import requests,concurrent.futures,csv,hashlib,pathlib
root=pathlib.Path('sources/complements')
urls={'xc.pdf':'https://product.torexsemi.com/system/files/series/xc6206.pdf','xc2.pdf':'https://www.torexsemi.com/file/xc6206/XC6206.pdf','pesd.pdf':'https://assets.nexperia.com/documents/data-sheet/PESD5V0S1UL.pdf','pesd.prm':'https://assets.nexperia.com/documents/spice-model/PESD5V0S1UL.prm','axp':'https://www.x-powers.com/en.php/Info/product_list/cat_id/30','ov':'https://www.iadiy.com/dvp-esp32-camera-module-ov3660','ti.zip':'https://www.ti.com/lit/zip/slvmcx1c','esp':'https://www.espressif.com/en/support/documents/technical-documents','torex':'https://product.torexsemi.com/en/series/xc6206','murata':'https://pim.murata.com/en-global/pim/details/?partNum=DFE201612E-R47M%3DP2','axpjlc':'https://jlcpcb.com/partdetail/X_Powers-AXP2101/C3036461'}
def download(k):
 u=urls[k]
 try:
  r=requests.get(u,timeout=12)
  if r.ok:(root/k).write_bytes(r.content)
  return k,u,r.status_code,len(r.content),hashlib.sha256(r.content).hexdigest()
 except Exception as e:return k,u,type(e).__name__
with concurrent.futures.ThreadPoolExecutor(5) as pool,open(root/'journal.csv','w') as f:
 csv.writer(f).writerows(pool.map(download,urls))
