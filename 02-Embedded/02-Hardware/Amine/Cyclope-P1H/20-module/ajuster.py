"""Lecture seule dans Blender. Projection des solides STEP depuis les terminaux."""
import bpy,csv,itertools
from mathutils import Vector
from pathlib import Path
assert abs(bpy.context.scene.unit_settings.scale_length-.001)<1e-8
scene=bpy.context.scene
def box(name):
    o=scene.objects[name]
    pts=[o.matrix_world@Vector(p) for p in o.bound_box]
    return [round(fn(p[i] for p in pts),5) for i in range(3) for fn in (min,max)]
def read(p):
    with open(p) as f:return list(csv.reader(f,delimiter=';'))[1:]
def save(p,head,data):
    with open(p+'.csv','w') as f:
        w=csv.writer(f,delimiter=';',lineterminator='\n')
        w.writerow(head.split())
        for row in data:w.writerow([round(x,6) if isinstance(x,float) else x for x in row])
solids={int(t[0]):list(map(float,t[1:])) for t in read('solides.csv')}
pads={int(t[1]):list(map(float,t[3:7])) for t in read('../19-monocarte/pastilles.csv') if t[0]=='U4' and t[1] and int(t[1])<=40}
term=[s for s in solids.values() if s[2]==0 and s[5]==.8]
assert len(term)==len(pads)==40
X=(pads[1][0]+pads[40][1])/2-9
Z=sum(pads[1][2:])/2-18.01
Y=box('Carte')[2]
assert abs(X-19)<1e-5 and abs(Z+12.45)<1e-5
def place(b,dz=0,solder=0):
    x,y,z,l,h,t=b
    return [X+x,X+l,Y-solder-t,Y-solder-z,Z+y+dz,Z+h+dz]
def overlap(a,b,i):
    return max(0,min(a[i+1],b[i+1])-max(a[i],b[i]))
joints=[]
for s in term:
    x,l,_,_,z,h=place(s)
    r=max(pads,key=lambda n:overlap([x,l,z,h],pads[n],0)*overlap([x,l,z,h],pads[n],2))
    a,b,c,d=pads[r]
    joints.append([r,x,l,z,h,min(x-a,b-l),min(z-c,d-h)])
assert len(set(i[0] for i in joints))==40
save('contacts','pastille Xmin Xmax Zmin Zmax marge_X marge_Z',sorted(joints))
shield=place(solids[194])
plate=box('Diffuseur')
pad=box('Pad')
area=overlap(shield,pad,0)*overlap(shield,pad,4)
assert abs(area-237)<1e-5
wall=box('Fond')[5]
top=box('Chant')[4]
rows=[]
for d in read('bord.csv'):
    tab=float(d[0])
    for name,cut,align,walltol,fix in [('nominal',0,0,0,0),('atelier',.2,.10,.10,.10),('cible',.2,.05,.05,.05)]:
        mod=.2 if cut else 0
        low=box('Carte')[4]-tab-wall-cut-walltol-fix
        high=top-Z-25.5-mod-align-walltol-fix
        dz=(high-low)/2
        rows.append([tab,float(d[1]),name,low,high,dz,(low+high)/2,7+dz,7.05+dz])
save('tolerances','extension règle profil bas_sans_décalage haut_sans_décalage décalage_Z_optimal pire_jeu_optimisé bord_haut début_interdit_RF',rows)
info=[['module',*place([0,0,0,18,25.5,3.1])],['blindage',*shield],['antenne_cuivre',*place(solids[43])]]
for name in ['Carte','Chant','Fond','Pad','Diffuseur','U4 antenne','U4 blindage']:
    info.append([name,*box(name)])
save(Path(bpy.data.filepath).stem,'objet Xmin Xmax Ymin Ymax Zmin Zmax',info)
thermal=[]
for h,s,dy in itertools.product([2.95,3.1,3.25],[0,.05,.1],[-.1,0,.1]):
    gap=Y+dy-h-s-plate[3]
    thermal.append([h,s,dy,gap,gap-(pad[3]-pad[2]),area])
save('contact','hauteur brasure erreur_Y jeu_mm résiduel_pad_mm surface_mm2',thermal)
