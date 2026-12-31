from pathlib import Path
exec(Path('../83-blocage/assemblage.py').read_text().split('avant=read')[0])
parts={o.get('reference_pcb'):o for o in s.objects if o.get('reference_pcb')}
for r in 'R301'.split():b.data.objects.remove(parts[r],do_unlink=True)
obs={o.name:tree(o) for o in s.objects if o.type=='MESH'}
mpn={r['Repère']:r['MPN'] for r in csv.DictReader(open('nomenclature-Marge.csv',encoding='utf-8-sig'),delimiter=';')}
done=set()
for r in csv.DictReader(open('corps.csv'),delimiter=';'):
 ref=r['ref']
 if ref not in 'U10 C44 R301'.split():continue
 o=bloc('96 '+ref,tuple(float(r[i]) for i in 'XYZ'),tuple(float(r['d'+i]) for i in 'xyz'),'2C4257' if ref=='U10' else 'AB8247')
 o['reference_pcb']=ref
 o['mpn']=mpn[ref]
 t=tree(o)
 hits=[n for n,g in obs.items() if n!='PCB • contour KiCad' and t.overlap(g)]
 print(ref,hits)
 assert not hits
 done.add(ref);obs[o.name]=t
assert len(done)==3
s['lot_principal']='96'
s.objects['82 J4.1']['signal']='SYS_V'
s['variante']='96 TPS22946, verrou 90'
b.ops.wm.save_as_mainfile(filepath=str(Path('Cyclope-Depart.blend').resolve()))
