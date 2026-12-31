from pathlib import Path
src=Path('../35-pack/packH35.cir').read_text()
for i in [3,0,4,5,6,7,8]:
 s=src.replace('.step param pathcase 0 2 1','.param pathcase='+str(i%3)).replace('.step param harness 0 2 1','.param harness='+str(i//3))
 if i in (0,3):s=s.replace('method=trap','method=gear')
 Path(f'chemin{i}H36.cir').write_text(s)
