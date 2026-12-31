from pathlib import Path
exec(Path('../83-blocage/assemblage.py').read_text().split('avant=read')[0])
assert read('positions.csv')==read('../83-blocage/positions.csv')
parts={o.get('reference_pcb'):o for o in s.objects if o.get('reference_pcb')}
obs={o.name:tree(o) for o in s.objects if o.type=='MESH'}
for r in csv.DictReader(open('corps.csv'),delimiter=';'):
 ref=r['ref']
 if ref not in ('Q2','R42','R43'):continue
 o=bloc('85 '+ref,tuple(float(r[i]) for i in 'XYZ'),tuple(float(r['d'+i]) for i in 'xyz'),'2C4257' if ref=='Q2' else 'AB8247')
 o['reference_pcb']=ref
 o['mpn']={'Q2':'DMG1012T-7','R42':'0402WGF1002TCE','R43':'0402WGF220JTCE'}[ref]
 t=tree(o)
 hits=[n for n,g in obs.items() if n!='PCB • contour KiCad' and t.overlap(g)]
 print(ref,hits)
 assert not hits
 obs[o.name]=t
parts['TP41']['signal']='INH'
parts['C41']['mpn']='CL05A225MQ5NSNC'
s.objects['83 R27']['valeur']='330'
for j,name in enumerate(('SYS','GND','MR_N','PB','RUN_EN','INH'),1):
 s.objects['82 J4.'+str(j)]['signal']=name
s['variante']='85 uniquement. J4.6 = INH.'
b.ops.wm.save_as_mainfile(filepath=str(Path('Cyclope-Interdit.blend').resolve()))
