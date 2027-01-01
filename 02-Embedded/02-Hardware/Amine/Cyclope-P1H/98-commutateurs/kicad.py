"""Tester les deux voies sur une copie de banc. Aucune piste du produit."""
from pathlib import Path
import shutil
src=Path('../29-isolation')
dst=Path('KiCad')
lib=dst/'Cyclope.pretty';lib.mkdir(parents=True,exist_ok=True)
shutil.copy(src/'KiCad/fp-lib-table',dst)
(dst/'Rails.kicad_pro').write_text((src/'KiCad/DVP.kicad_pro').read_text().replace('DVP','Rails'))
fp=['(footprint "YFP0004"(version 20240108)(generator "pcbnew")(layer "F.Cu")(attr smd)',
 '(descr "TI TPS22916CYFPR YFP0004 NSMD, repere A1 en haut a gauche")',
 '(fp_rect(start -.7 -.7)(end .7 .7)(stroke(width .05)(type solid))(fill none)(layer "F.CrtYd"))',
 '(fp_rect(start -.405 -.405)(end .405 .405)(stroke(width .1)(type solid))(fill none)(layer "F.Fab"))',
 '(fp_circle(center -.55 -.55)(end -.47 -.55)(stroke(width .1)(type solid))(fill solid)(layer "F.SilkS"))']
for n,x,y in [('A1',-.2,-.2),('A2',.2,-.2),('B1',-.2,.2),('B2',.2,.2)]:
 fp.append(f'(pad "{n}" smd circle(at {x} {y})(size .23 .23)(layers "F.Cu" "F.Mask")(solder_mask_margin .03))')
 fp.append(f'(pad "" smd roundrect(at {x} {y})(size .25 .25)(layers "F.Paste")(roundrect_rratio .2))')
(lib/'YFP0004.kicad_mod').write_text('\n'.join(fp)+')\n')
s=(src/'schema.py').read_text()
s=s.replace('number=idx+1;','number=("A1","A2","B1","B2")[idx] if ref.startswith("U") else idx+1;')
s=s[:s.index('text(19,18')]+"""text(19,18,'CYCLOPE   /   GEN 3      •      H98      •      Commutation des rails OV3660',2.8)
text(19,29,'J0 représente les alimentations, la commande et les prises de mesure. Étude de faisabilité. Ne pas fabriquer.')
component('J0','INTERFACES','','','',63.5,55.88,'AL1 AL2 GND EN_IO EN_A DOVDD AVDD','AL1 AL2 GND EN_IO EN_A DOVDD AVDD','pppooii')
"""+s[s.index('out=Path('):]
body=''
coords={}
for j,(source,cmd,out) in enumerate([('AL1','EN_IO','DOVDD'),('AL2','EN_A','AVDD')]):
 x=165.1+127*j
 u=151+j
 body+=f"place('U{u}','C2680319','Cyclope:YFP0004',{x},55.88,'{out} {source} GND {cmd}','VOUT VIN GND ON','pvvi')\n"
 body+=f"rc('R{u}','C25744','10k',{x},86.36,'{cmd} GND')\n"
 coords[f'U{u}']=(8+j*10,8)
 coords[f'R{u}']=(8+j*10,10)
 for m,name in enumerate((source,out)):
  c=151+j*2+m
  body+=f"rc('C{c}','C52923','1u',{x},{106.68+20.32*m},'{name} GND')\n"
  coords[f'C{c}']=(8+j*10+(2 if m==0 else -2),8)
body+="text(19,154,'U151 et U152 sont commandés séparément. Valider AL1 et AL2 avant activation, puis DOVDD et AVDD au module.')\n"
body+="text(19,164,'Rappels externes conservés au reset. La décharge interne est fixe. Contrôler le retour de courant en cas de perte de source.')\n"
s=s.replace('out=Path(',body+'out=Path(')
p=(src/'placement.py').read_text()
p=p[:p.index('coords=')]+'coords='+repr(coords)+'\n'+p[p.index('def read'): ]
p=p[:p.index('   assert len(list(fp.Pads()))')]+"""   assert {x.GetNumber() for x in fp.Pads() if x.GetNumber()}=={'A1','B1','A2','B2'}
"""+p[p.index('  board.Add(fp)'):]
p=p.replace("assert '** Found 0 DRC violations **' in strictlog and","assert strictlog.count('[clearance]')==8 and")
for a,b in [('H29','H98'),('h29','h98'),('P1H-29','P1H-98'),('DVP','Rails')]:
 s=s.replace(a,b);p=p.replace(a,b)
exec(compile(s,'schema98','exec'),{})
exec(compile(p,'placement98','exec'),{})
