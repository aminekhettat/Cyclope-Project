from pathlib import Path
exec(Path('../83-blocage/assemblage.py').read_text().split('avant=read')[0])
for f in ('positions.csv','corps.csv'):
 assert read(f)==read('../88-impulsion/'+f)
parts={o.get('reference_pcb'):o for o in s.objects if o.get('reference_pcb')}
parts['C41']['mpn']='GRM1555C1H331JA01D'
s['variante']='90 avec R7 150 ohms et C4, C41 330 pF'
for r,m in [('C4','GRM1555C1H331JA01D'),('R7','0402WGF1500TCE')]:
 s['verrou_'+r]=m
b.ops.wm.save_as_mainfile(filepath=str(Path('Cyclope-Fronts.blend').resolve()))
