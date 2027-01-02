from collections import Counter
import json,re
from pathlib import Path
for mode in ('Projet','JLCPCB','PCBWay'):
 v=json.loads(Path('../238-druid/test-reports/H227/'+mode+'.json').read_text())['violations']
 print(mode,Counter(a['type'] for a in v))
 with open(mode+'.txt','w') as f:
  for a in v:
   items=a['items']
   print(a['type'],*[str(list(i['pos'].values()))+re.sub('sur .*','',i['description']) for i in items],a['description'],file=f)
