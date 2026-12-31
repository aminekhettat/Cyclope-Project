from pathlib import Path
exec(Path('../83-blocage/assemblage.py').read_text().split('avant=read')[0])
assert read('positions.csv')==read('../88-impulsion/positions.csv')
parts={o.get('reference_pcb'):o for o in s.objects if o.get('reference_pcb')}
b.data.objects.remove(parts["C42"],do_unlink=True)
obs={o.name:tree(o) for o in s.objects if o.type=='MESH'}
for r in csv.DictReader(open('corps.csv'),delimiter=';'):
 ref=r['ref']
 if ref!="R44":continue
 o=bloc('89 '+ref,tuple(float(r[i]) for i in 'XYZ'),tuple(float(r['d'+i]) for i in 'xyz'),'2C4257' if ref=='Q2' else 'AB8247')
 o['reference_pcb']=ref
 o["mpn"]="0402WGF4702TCE"
 t=tree(o)
 hits=[n for n,g in obs.items() if n!='PCB • contour KiCad' and t.overlap(g)]
 print(ref,hits)
 assert not hits
 obs[o.name]=t
parts['R42']['mpn']='0402WGF4702TCE'
s['variante']='89 avec verrou 88, R44 reliée à VBUS'
b.ops.wm.save_as_mainfile(filepath=str(Path('Cyclope-Polarisation.blend').resolve()))
