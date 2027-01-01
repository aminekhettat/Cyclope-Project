"""Lecture publique par code fournisseur. Sauvegarder les pages hors dépôt."""
import json,csv,sys,re,html,datetime,hashlib,time,subprocess
from pathlib import Path
from collections import Counter
cache=Path(sys.argv[1]);cache.mkdir(parents=True,exist_ok=True)
def rows(p):
 with open(p,encoding='utf-8-sig') as f:return list(csv.reader(f,delimiter=';'))[1:]
sources=[rows('../../Cyclope-P1E/Dossier/Catalogue.csv'),rows('../68-isolement-usb/reperes.csv')]
counts=[Counter(r[j] for r in data if r[j]) for j,data in zip((4,2),sources)]
print([sum(c.values()) for c in counts],flush=True)
with open('masses_lcsc.csv','w') as f:
 w=csv.writer(f,delimiter=';',lineterminator='\n')
 w.writerow('code P1E H68 libellé valeur_brute grammes_app Cote UTC SHA256 URL'.split())
 for code in sorted(set.union(*map(set,counts))):
  assert re.fullmatch('C[0-9]+',code),code
  p=cache/code
  url=f'https://www.lcsc.com/product-detail/{code}.html'
  if not p.exists():
   r=subprocess.run(['curl','-fsSL','--max-time','16',url],capture_output=True)
   if not r.returncode and b'productWeight' in r.stdout:p.write_bytes(r.stdout)
   elif b'429' in r.stderr:raise RuntimeError('limite de consultation')
   time.sleep(.65)
  if not p.exists():
   w.writerow([code,counts[0][code],counts[1][code],'','','','absent','','',url]);continue
  s=p.read_text()
  data=json.loads(s.split('id="__NEXT_DATA__"')[1].split('>',1)[1].split('</script>')[0])['props']['pageProps']['webData']
  assert data['productCode']==code,(code,data['productCode'])
  raw=data.get('productWeight')
  name=data['productModel']
  g=round(float(raw)*1000,7) if raw else ''
  ok=bool(raw and g>0 and abs(float(data['weight'])-g)<.00051)
  w.writerow([code,counts[0][code],counts[1][code],name,raw,g,'double' if ok else 'à vérifier',datetime.datetime.fromtimestamp(p.stat().st_mtime,datetime.timezone.utc).isoformat(timespec='seconds'),hashlib.sha256(p.read_bytes()).hexdigest(),url]);f.flush()
