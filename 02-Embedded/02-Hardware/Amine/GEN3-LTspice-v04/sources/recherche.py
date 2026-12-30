import requests,csv,re,concurrent.futures as cf,pathlib
p=pathlib.Path
catalog={r['lcsc']:r for r in csv.DictReader(next(p('../..').glob('GEN*/jlc*csv')).open())}
urls={i:catalog[i]['partdetail_url'] if i in catalog else 'https://jlcpcb.com/partdetail/'+i for i in 'C3036461 C2913202 C2845237 C668312 C45783 C15850 C14663 C85402 C25803 C22975 C23186 C165948 C15849 C21190 C23265 C23194'.split()}
urls.update(C3036461='https://jlcpcb.com/partdetail/X_Powers-AXP2101/C3036461',pesd='https://assets.nexperia.com/documents/data-sheet/PESD5V0S1UL.pdf',nex='https://www.nexperia.com/product/PESD5V0S1UL',ti='https://www.ti.com/lit/zip/slvmcx1c',murata='https://www.murata.com/en-global/tool/data/sparameterdata/spice',esp='https://www.espressif.com/en/support/documents/technical-documents',cam='https://www.iadiy.com/dvp-esp32-camera-module-ov3660',axp='https://www.x-powers.com/en.php/Info/product_list/cat_id/30')
def get(k):
 try:
  r=requests.get(urls[k],timeout=18)
  if r.ok:p('sources/cache/'+k).write_bytes(r.content)
  return [k,urls[k],r.status_code,len(r.content),','.join(set(re.findall(r'(?i)\b(?:spice|pspice|ltspice|s-parameter|IBIS)\b',r.text))) if not k.startswith('C') else '']
 except Exception as e:return [k,urls[k],type(e).__name__]
p('sources/cache').mkdir(exist_ok=True)
with cf.ThreadPoolExecutor(5) as ex:csv.writer(open('sources/recherche.csv','w')).writerows(ex.map(get,urls))
