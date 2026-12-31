from pathlib import Path
src=Path('../18-integration/extraire.py').read_text()
exec(src.replace("if r.startswith('U')","if r.startswith(('U','Q'))").replace("dx,dz=1.6,6.32","dx,dz=1.6,9.68;z+=.56"))
