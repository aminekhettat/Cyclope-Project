from pathlib import Path
exec(Path('../83-blocage/assemblage.py').read_text().split('avant=read')[0])
assert read('positions.csv')==read('../86-isolement/positions.csv')
parts={o.get('reference_pcb'):o for o in s.objects if o.get('reference_pcb')}
obs={o.name:tree(o) for o in s.objects if o.type=='MESH'}
for r in csv.DictReader(open('corps.csv'),delimiter=';'):
 ref=r['ref']
 if ref!="C42":continue
 o=bloc('87 '+ref,tuple(float(r[i]) for i in 'XYZ'),tuple(float(r['d'+i]) for i in 'xyz'),'2C4257' if ref=='Q2' else 'AB8247')
 o['reference_pcb']=ref
 o["mpn"]="CL05B103KA5NNNC"
 t=tree(o)
 hits=[n for n,g in obs.items() if n!='PCB • contour KiCad' and t.overlap(g)]
 print(ref,hits)
 assert not hits
 obs[o.name]=t
parts['R42']['mpn']='0402WGF4701TCE'
parts['C41']['mpn']='GRM1555C1H332JE01D'
if 'R41' in parts:parts['R41']['mpn']='0402WGF1002TCE'
s['variante']='87 uniquement. C42 sur INH.'
b.ops.wm.save_as_mainfile(filepath=str(Path('Cyclope-Front.blend').resolve()))
