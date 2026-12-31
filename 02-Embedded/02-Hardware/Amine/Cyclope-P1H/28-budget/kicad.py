"""Trois projections sans piste. Les éléments inchangés restent des interfaces virtuelles."""
from pathlib import Path
import shutil,subprocess
src=Path('../27-logique')
for option in ('discrets','mixte','double'):
 p=Path(option)
 k=p/'KiCad';lib=k/'Cyclope.pretty';lib.mkdir(parents=True,exist_ok=True)
 shutil.copy(src/'KiCad/fp-lib-table',k)
 (k/'Budget.kicad_pro').write_text((src/'KiCad/Verrou.kicad_pro').read_text().replace('Verrou','Budget'))
 fp=['(footprint "YC124" (version 20240108)(generator "pcbnew")(layer "F.Cu")(attr smd)',
 '(descr "YAGEO YC124 4x0402, guide montage fig.5 table 3")',
 '(fp_rect(start -1.15 -1.3)(end 1.15 1.3)(stroke(width 0.05)(type solid))(fill none)(layer "F.CrtYd"))',
 '(fp_rect(start -.5 -1)(end .5 1)(stroke(width 0.1)(type solid))(fill none)(layer "F.Fab"))',
 '(fp_circle(center -.64 -1.1)(end -.58 -1.1)(stroke(width .08)(type solid))(fill solid)(layer "F.SilkS"))']
 for n in range(1,9):
  x,y=(-.65,(n-2.5)*.5) if n<=4 else (.65,(6.5-n)*.5)
  fp.append(f'(pad "{n}" smd rect(at {x} {y})(size .5 .3)(layers "F.Cu" "F.Paste" "F.Mask"))')
 (lib/'YC124.kicad_mod').write_text('\n'.join(fp)+')\n')
 def adapt(s):
  return s.replace("('../19-monocarte','.')","('../../19-monocarte','../../24-front','..')").replace('../../Cyclope-P1G','../../../Cyclope-P1G').replace('Verrou','Budget').replace('h27/',f'h28/{option}/').replace('F7','H28').replace('P1H-27','P1H-28')
 s=adapt((src/'schema.py').read_text())
 s=s[:s.index('text(19,18')]+f"""text(19,18,'CYCLOPE   /   GEN 3      •      H28      {option.upper()}     •     Essai de regroupement',2.8)
text(19,29,'J0 représente les interfaces de la monocarte. Les signaux caméra en drain ouvert ne reçoivent aucun rappel 3,3 V.')
component('J0','INTERFACES','','','',63.5,55.88,'DOVDD GND SCL PWDN SDA RESET EN_IO EN_A EN_D MCLK STOP STOP_N','DOVDD GND IO21 IO13 IO14 IO12 IO39 IO41 IO42 IO11 IO45 MR_N','ppddddooooox')
place('Q281','C151480','Package_TO_SOT_SMD:SOT-23',142.24,182.88,'STOP GND STOP_N','G S D','ixd')
rc('R28','C25744','10k',66.04,182.88,'STOP GND')
text(19,157,'Commande proposée pour STOP_N. R28 maintient le strap GPIO45 bas. U81 fournit le rappel de MR dans le domaine SYS.')
text(19,218,'RESET désigne le côté caméra du pont R33. MCLK désigne la sortie GPIO11 en amont du tampon de H16.')
text(19,229,'Les réseaux utilisent quatre éléments isolés entre 1 et 8, 2 et 7, 3 et 6, 4 et 5.')
"""
 coords={'Q281':(21,5),'R28':(21,7.8)}
 for j,(rn,code,common,signals,refs,value) in enumerate([('RN281','C728724','DOVDD','SCL PWDN SDA RESET','R24 R162 R25 R161','2k2'),('RN282','C136853','GND','MCLK EN_IO EN_A EN_D','R164 R151 R152 R153','10k')]):
  x=152.4+101.6*j
  if option=='discrets' or (j and option!='double'):
   for i,(net,ref) in enumerate(zip(signals.split(),refs.split())):
    c='C25744' if j else 'C25879'
    s+=f"rc('{ref}','{c}','{value}',{x},{55.88+15.24*i},'{net} {common}')\n"
    coords[ref]=(6+7*j,4+1.25*i)
  else:
   s+=f"place('{rn}','{code}','Cyclope:YC124',{x},55.88,'{signals} {common} {common} {common} {common}','R1 R2 R3 R4 R4 R3 R2 R1','xxxxxxxx',val='4x{value}')\n"
   coords[rn]=(6+7*j,5)
 raw=adapt((src/'schema.py').read_text())
 s+=raw[raw.index("out=Path('KiCad/"):raw.index('assert {k for k,v')]+raw[raw.index("print('Broches vérifiées'"):]
 (p/'schema.py').write_text(s)
 t=adapt((src/'placement.py').read_text())
 t=t[:t.index('coords=dict')]+'coords='+repr(coords)+'\n'+t[t.index('def read'):]
 t=t[:t.index("   if ref=='U84'")]+"""  if ref.startswith('RN'):
   assert len(list(fp.Pads()))==8
   for i in range(1,5):
    u=fp.FindPadByNumber(str(i));v=fp.FindPadByNumber(str(9-i))
    assert u.GetPosition().y==v.GetPosition().y
    assert u.GetSize().x==500000 and u.GetSize().y==300000
    assert v.GetNetname().endswith('/DOVDD' if ref=='RN281' else '/GND')
"""+t[t.index('  board.Add(fp)'):]
 (p/'placement.py').write_text(t)
 for f in ('schema.py','placement.py'):
  with (p/'implantation.txt').open('a' if f=='placement.py' else 'w') as log:
   subprocess.run(['python3',f],cwd=p,check=True,stdout=log)
