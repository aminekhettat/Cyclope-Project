from pathlib import Path
exec(Path('../83-blocage/assemblage.py').read_text().split('avant=read')[0])
assert read('positions.csv')==read('../91-uvlo/positions.csv')
parts={o.get('reference_pcb'):o for o in s.objects if o.get('reference_pcb')}
b.data.objects.remove(parts["C43"],do_unlink=True)
obs={o.name:tree(o) for o in s.objects if o.type=='MESH'}
for r in csv.DictReader(open('corps.csv'),delimiter=';'):
 ref=r['ref']
 if ref !="D6":continue
 o=bloc('92 '+ref,tuple(float(r[i]) for i in 'XYZ'),tuple(float(r['d'+i]) for i in 'xyz'),'2C4257' if ref=='D6' else 'AB8247')
 o['reference_pcb']=ref
 o["mpn"]="XL-0201UBC"
 t=tree(o)
 hits=[n for n,g in obs.items() if n!='PCB • contour KiCad' and t.overlap(g)]
 print(ref,hits)
 assert not hits
 obs[o.name]=t
parts['R16']['mpn']='0402WGF1653TCE'
s['variante']='92 avec verrou 90 et limiteur UV'
b.ops.wm.save_as_mainfile(filepath=str(Path('Cyclope-Limiteur.blend').resolve()))
