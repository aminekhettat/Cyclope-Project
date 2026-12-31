from pathlib import Path
exec(Path('../83-blocage/assemblage.py').read_text().split('avant=read')[0])
assert read('positions.csv')==read('../90-fronts/positions.csv')
parts={o.get('reference_pcb'):o for o in s.objects if o.get('reference_pcb')}
for r in 'U2 R3 R4 R16 R17 R18 C36 C37'.split():b.data.objects.remove(parts[r],do_unlink=True)
obs={o.name:tree(o) for o in s.objects if o.type=='MESH'}
mpn={r['Repère']:r['MPN'] for r in csv.DictReader(open('nomenclature-Marge.csv',encoding='utf-8-sig'),delimiter=';')}
done=set()
for r in csv.DictReader(open('corps.csv'),delimiter=';'):
 ref=r['ref']
 if ref not in 'U2 R3 C36 C37 R126'.split():continue
 o=bloc('93 '+ref,tuple(float(r[i]) for i in 'XYZ'),tuple(float(r['d'+i]) for i in 'xyz'),'2C4257' if ref=='U2' else 'AB8247')
 o['reference_pcb']=ref
 o['mpn']=mpn[ref]
 t=tree(o)
 hits=[n for n,g in obs.items() if n!='PCB • contour KiCad' and t.overlap(g)]
 print(ref,hits)
 assert not hits
 done.add(ref);obs[o.name]=t
assert len(done)==5
s['variante']='93 BQ24315, verrou 90'
b.ops.wm.save_as_mainfile(filepath=str(Path('Cyclope-Protection.blend').resolve()))
