import csv,subprocess,time,sys,html,re,json,datetime
from pathlib import Path
src=list(csv.DictReader(open('../18-integration/achats-etude.csv',encoding='utf-8-sig'),delimiter=';'))
src.append(dict(code='C337496',MPN='TCA9406DCTR',quantite='1'))
tmp=Path(sys.argv[1]);tmp.mkdir(exist_ok=True,parents=True)
for r in src:
 code=r['code'];f=tmp/code;url='https://jlcpcb.com/partdetail/'+code
 if not f.exists():
  print(code,flush=True)
  c=subprocess.run(['curl','-fsSL','--max-time','14','-o',str(f),url])
  if c.returncode and f.exists():f.unlink()
  time.sleep(1)
