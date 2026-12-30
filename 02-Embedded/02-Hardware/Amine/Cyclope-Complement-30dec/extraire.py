import re,csv,pathlib,math
import sys
for path in sorted(map(pathlib.Path,sys.argv[1:]) if sys.argv[1:] else pathlib.Path('rapide').glob('F*.cir')):
 s=path.with_suffix(".log").read_text(encoding="latin1")
 assert 'Total elapsed time' in s and 'failed' not in s.lower().replace('direct newton iteration failed to find operating point.', ''),path
 rows=[dict(x.split('=') for x in l.split()) for l in re.findall(r'^\.step (.*)',s,re.M)]
 assert rows
 for block in re.split('Measurement: ',s)[1:]:
  name=block.splitlines()[0].strip()
  vals=re.findall(r'^\s*(\d+)\s+([-+.\deE]+)',block,re.M)
  assert len(vals)==len(rows),(path,name)
  for i,v in vals:
   assert math.isfinite(float(v))
   rows[int(i)-1][name]=v
 assert len(rows[0])>len(re.findall(r'^\.step',path.read_text(),re.M))
 with open(path.stem+'.csv','w') as f:
  w=csv.DictWriter(f,rows[0],delimiter=';')
  w.writeheader()
  w.writerows(rows)
 print(path,len(rows))
