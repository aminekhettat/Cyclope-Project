from parametres import *
import json
from pathlib import Path
src=Path('vue.modele').read_text()
for k in ['bilan','allocations','postes','temperatures']:
 src=src.replace('@'+k+'@',json.dumps(lirecsv(k),ensure_ascii=False,separators=(',',':')))
src=src.replace('@versions@',''.join(f'<option value="{tag}" {"selected" if tag=="X5.5" else ""}>{tag} · {l} × {h} × {e} mm</option>' for tag,l,h,e,a in variants))
Path('comparatif.html').write_text(src)
