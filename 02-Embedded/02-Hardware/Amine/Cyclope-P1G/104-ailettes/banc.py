"""Surface Blender et analogie thermique du lot 69."""
from pathlib import Path
import csv
rows=list(csv.DictReader(open('geometrie.csv'),delimiter=';'))
a,v=([float(r[k]) for r in rows] for k in ('ajout_surface_mm2','volume_mm3'))
assert len(rows)==2 and a[0]==a[1] and v[0]==v[1]
s=Path('../69-cadrage/cadence69.cir').read_text()
s=f"""P1G104 External ribs on one side, thermal network derived from lot 69
.step param profil list 0 1 2 3 4
.step param amb list 25 30 35
.step param h list 8 13
.step param support list 20 80
.step param version list 0 1 2 3
.param gap=0 mode=if(profil==3,2,1) waitamp=if(profil==0,.005,.02)
.param capture=table(profil,0,.015,1,.015,2,.040,3,.04,4,.08)
.param tx=table(profil,0,.008,1,.008,2,.020,3,.020,4,.08)
.param addition={a[0]}u zone=1.056m capacite={v[0]*.0015:.6f}
.param rendement=table(version,0,1,1,.3,2,.60,3,1)
.param correction=if(version==0,0,(zone+addition)*rendement-zone)
"""+s[s.index('.param busy'):]
s=s.replace('area/2-surf-if(gap>0,screen,0)','area/2-surf+correction').replace('Cf avant 0 6.4','Cf avant 0 {6.4+if(version==0,0,capacite)}')
s=s.replace('.end\n','''.meas tran tmax MAX max(max(V(point),V(avant)),V(arriere))
.meas tran energie PARAM 2*3.7*ibat
.end
''')
Path('nervures104.cir').write_text(s)
