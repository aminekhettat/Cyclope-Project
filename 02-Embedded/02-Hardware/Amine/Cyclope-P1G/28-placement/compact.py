"""Reprendre les huit feuilles avec les deux boîtiers compacts et les nouvelles empreintes."""
from pathlib import Path
src=Path('../26-commande/generer.py').read_text()
split_at=src.index('def fx(')
exec(src[:split_at])
shutil.copytree('../26-commande/KiCad/Cyclope.pretty',D/'Cyclope.pretty',dirs_exist_ok=True)
shutil.copy('../27-format/KiCad/Cyclope.pretty/RJW0024A.kicad_mod',D/'Cyclope.pretty')
import dgk
(D/'Cyclope.pretty/Mesure06.kicad_mod').write_text('(footprint "Mesure06"(version 20240108)(generator "pcbnew")(layer "F.Cu")(attr smd exclude_from_pos_files exclude_from_bom)(fp_circle(center 0 0)(end .57 0)(stroke(width .05)(type default))(fill none)(layer "F.CrtYd"))(pad "1" smd circle(at 0 0)(size .6 .6)(layers "F.Cu" "F.Mask")))')
for ref,(p,v,fp,pins,code) in list(parts.items()):
 if ref.startswith('TP'):fp='Cyclope:Mesure06'
 if ref=='U103':fp='Cyclope:DGK0008A'
 if ref in ('U301','U302'):
  fp='Cyclope:RJW0024A';code=('C2859949','SN74AXC8T245RJWR')
  pins=[(str(j+1),*row[1:]) for j,row in enumerate(pins[1:]+pins[:1])]
 parts[ref]=(p,v,fp,pins,code)
exec(src[split_at:].replace('P1G-26','P1G-28').replace('Révision 26','Révision 28').replace('name,mod=fp.split',"""if fp.startswith('Cyclope:'):continue
 name,mod=fp.split"""))
# Réserver le débord de soudure des deux peignes sur la carte réceptrice.
for mod,y0,y1 in [('Verrou9',-4.53,5.65),('Ruban6',-3.41,3.41)]:
 path=D/'Boutons.pretty'/(mod+'.kicad_mod')
 path.write_text(path.read_text().rstrip()[:-1]+f'(fp_rect(start -1.05 {y0})(end 1.05 {y1})(stroke(width .05)(type default))(fill none)(layer "F.CrtYd")))')
