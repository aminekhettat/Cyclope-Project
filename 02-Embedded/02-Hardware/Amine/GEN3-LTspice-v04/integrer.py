from pathlib import Path as P
import re
for v in [15,28]:
 name=f'TLV755{v}P_TRANS.lib'
 s=(P('modeles' if v==15 else 'sources')/name).read_text()
 for key in set(re.findall(r'^\.(?:subckt|model)\s+(\S+)',s,re.M|re.I)):
  if not key.startswith('TLV'):s=re.sub(r'(?<!\w)'+re.escape(key)+r'(?!\w)',f'CAM{v}_'+key,s,flags=re.I)
 P(f'modeles/cam{v}.lib').write_text(s)
