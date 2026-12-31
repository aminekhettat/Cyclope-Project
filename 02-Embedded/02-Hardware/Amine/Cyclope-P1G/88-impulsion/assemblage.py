from pathlib import Path
exec(Path('../83-blocage/assemblage.py').read_text().split('avant=read')[0])
avant=read('../87-marges/positions.csv')
apres=read('positions.csv')
assert {i for i in apres if apres[i]!=avant[i]}=={'R27'}
r=apres['R27']
o=s.objects['83 R27']
x,z,dx,dz,h=[float(r[k]) for k in ('x','z','dx','dz','h')]
o.location=(x,5.95+h/2,z)
o.dimensions=(dx,h,dz)
o['mpn']='0603WAF3300T5E'
o['valeur']='330'
b.context.view_layer.update()
t=tree(o)
hits=[g.name for g in s.objects if g.type=='MESH' and g.name not in (o.name,'F7 Carte') and t.overlap(tree(g))]
print('R27',hits)
assert not hits
parts={q.get('reference_pcb'):q for q in s.objects if q.get('reference_pcb')}
for r,m in zip(['R42','C41','C42'],['0402WGF1002TCE','GRM1555C1H102JA01D','GRM1555C1H332JE01D']):parts[r]['mpn']=m
s['variante']='88B. R27 en 0603, C42 de 3,3 nF'
b.ops.wm.save_as_mainfile(filepath=str(Path('Cyclope-Impulsion.blend').resolve()))
