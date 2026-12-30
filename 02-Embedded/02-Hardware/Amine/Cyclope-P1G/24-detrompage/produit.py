from pathlib import Path
s=Path('../18-integration/lateral.py').read_text()
exec(s[:s.index('b.ops.wm.save_as_mainfile')])
m=Path('../22-maintien/maintien.py').read_text()
exec(m[m.index('for sign'):].replace('Cyclope-Maintien','Cyclope-Verrou').replace('maintien.png','verrou.png'))
