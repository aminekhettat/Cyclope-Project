from pathlib import Path
import shutil
k=Path('KiCad')
lib=k/'Cyclope.pretty';lib.mkdir(parents=True,exist_ok=True)
src=Path('../28-budget/mixte')
shutil.copy(src/'KiCad/fp-lib-table',k)
(k/'DVP.kicad_pro').write_text((src/'KiCad/Budget.kicad_pro').read_text().replace('Budget','DVP'))
fp=['(footprint "RUT0012A"(version 20240108)(generator "pcbnew")(layer "F.Cu")(attr smd)',
 '(descr "TXU0104 RUT0012A TI 4220310/A")',
 '(fp_rect(start -1.3 -1.5)(end 1.3 1.5)(stroke(width 0.05)(type solid))(fill none)(layer "F.CrtYd"))',
 '(fp_rect(start -.85 -1)(end .85 1)(stroke(width 0.1)(type solid))(fill none)(layer "F.Fab"))',
 '(fp_circle(center -.88 -1.19)(end -.8 -1.19)(stroke(width .1)(type solid))(fill solid)(layer "F.SilkS"))']
for n in range(1,13):
 x,y,w,h=(-.7,(n-3)*.4,.7,.2) if n<=5 else (.7,(9-n)*.4,.7,.2) if 7<=n<=11 else (0,.85 if n==6 else -.85,.2,.7)
 fp.append(f'(pad "{n}" smd roundrect(at {x} {y})(size {w} {h})(layers "F.Cu" "F.Paste" "F.Mask")(roundrect_rratio .25))')
(lib/'RUT0012A.kicad_mod').write_text('\n'.join(fp)+')\n')
def adapt(f):
 return (src/f).read_text().replace('H28','H29').replace('h28/mixte','h29').replace('P1H-28','P1H-29').replace('Budget','DVP').replace('../../../Cyclope-P1G','../../Cyclope-P1G').replace("('../../19-monocarte','../../24-front','..')","('../19-monocarte','.')")
a=adapt('schema.py')
s=a[:a.index('text(19,18')]+"""text(19,18,'CYCLOPE   /   GEN 3      •      H29      •      Isolation des onze retours caméra',2.8)
text(19,29,'J0 représente le capteur et U4 sur la monocarte. EN_D est une hypothèse à vérifier en arrêt brutal.')
"""
signals='D0 D1 D2 D3 D4 D5 D6 D7 HREF VSYNC PCLK'.split()
nets=['DOVDD','GND','V33','EN_D']+['A_'+v for v in signals]+signals
s+=f"component('J0','INTERFACES','','','',63.5,55.88,'{' '.join(nets)}','{' '.join(nets)}','pppo{'o'*11}{'i'*11}')\n"
coords={}
for j in range(3):
 x=157.48+91.44*j
 xx=6+8*j
 group=signals[j*4:j*4+4]
 pins=['DOVDD']+['A_'+v for v in group]+(['GND'] if j==2 else [])+['GND']+(['NC'] if j==2 else [])+group[::-1]+['V33','EN_D']
 s+=f"place('U{291+j}','C5187176','Cyclope:RUT0012A',{x},55.88,'{' '.join(pins)}','VCCA A1 A2 A3 A4 GND B4Y B3Y B2Y B1Y VCCB OE','viiiivttttvi')\n"
 coords['U'+str(291+j)]=(xx,6)
 for i,net in enumerate(('DOVDD','V33')):
  ref='C'+str(291+j*2+i)
  s+=f"rc('{ref}','C1525','100n',{x},{106.68+20.32*i},'{net} GND')\n"
  coords[ref]=(xx+(-1.25 if not i else 1.25),3.7)
s+="text(19,159,'PCLK, HREF et VSYNC partagent U293. La voie A4 inutilisée est au potentiel de masse. B4Y sans connexion.')\n"
Path('schema.py').write_text(s+a[a.index("out=Path('KiCad/"):])
a=adapt('placement.py')
s=a[:a.index('coords=')]+'coords='+repr(coords)+'\n'+a[a.index('def read'):]
s=s[:s.index("  if ref.startswith('RN')")]+"""  if ref.startswith('U'):
   assert len(list(fp.Pads()))==12
   for i in range(2,6):
    v=fp.FindPadByNumber(str(i)).GetNetname().split('/')[-1]
    z=fp.FindPadByNumber(str(12-i)).GetNetname().split('/')[-1]
    assert (ref=='U293' and i==5 and v=='GND' and 'unconnected' in z) or v=='A_'+z
"""+s[s.index('  board.Add(fp)'):]
Path('placement.py').write_text(s)
