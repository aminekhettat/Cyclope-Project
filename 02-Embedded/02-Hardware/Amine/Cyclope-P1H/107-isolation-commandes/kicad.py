"""Étude sur copie. RSV0016A selon le plan TI."""
from pathlib import Path
import shutil,pcbnew as k
src=Path('../29-isolation')
dst=Path('KiCad')
lib=dst/'Cyclope.pretty';lib.mkdir(parents=True,exist_ok=True)
for f in ('fp-lib-table','DVP.kicad_pro'):shutil.copy(src/'KiCad'/f,dst)
fp=k.FootprintLoad('/usr/share/kicad/footprints/Package_DFN_QFN.pretty','UQFN-16_1.8x2.6mm_P0.4mm')
fp.SetFPID(k.LIB_ID('Cyclope','RSV0016A'))
fp.SetValue('RSV0016A')
fp.SetLibDescription('TI RSV0016A TMUX1511, motif cuivre selon exemple fabricant')
for pad in fp.Pads():
 i=int(pad.GetNumber());j=(i-1)//4
 a=-.6+.4*((i-1)%4)
 x,y=[(-.8,a),(a,1.2),(.8,-a),(-a,-1.2)][j]
 l=.7 if i==1 else .6
 pad.SetPosition(k.VECTOR2I_MM(x,y))
 pad.SetSize(k.VECTOR2I_MM(*((.2,l) if j%2 else (l,.2))))
k.PCB_IO_KICAD_SEXPR().FootprintSave(str(lib.resolve()),fp)
nets='CHIP_PU GPIO14 SIOD CHIP_PU GPIO21 SIOC GND GND RESETB GPIO12 CHIP_PU GND PWDN_Q GPIO13 CHIP_PU SYS'
s=(src/'schema.py').read_text()
s=s[:s.index('text(19,18')]+f"""text(19,18,'CYCLOPE   /   GEN 3      •      H107      •      Isolation des quatre commandes OV3660',2.8)
text(19,29,'J0 représente les interfaces du banc. Projection sur carte unique pour comparaison. Ne pas fabriquer.')
component('J0','INTERFACES','','','',63.5,55.88,'SYS GND CHIP_PU GPIO14 GPIO21 GPIO12 GPIO13 SIOD SIOC RESETB PWDN_Q','SYS GND CHIP_PU GPIO14 GPIO21 GPIO12 GPIO13 SIOD SIOC RESETB PWDN_Q','ppoxxxxxxxx')
place('U107','C2673275','Cyclope:RSV0016A',190.5,55.88,'{nets}','SEL1 S1 D1 SEL2 S2 D2 NC GND D3 S3 SEL3 NC D4 S4 SEL4 VDD','ixxixxxvxxixxxiv')
rc('C107','C1525','100n',299.72,55.88,'SYS GND')
text(19,120,'PWDN_Q rejoint la commande via Q601. Les rappels restent côté capteur sur DOVDD commuté. Les broches NC sont reliées à GND.')
text(19,131,'Une perte rapide de V33 peut précéder la chute de CHIP_PU. Ne pas considérer le circuit comme une protection qualifiée.')
"""+s[s.index('out=Path('):]
p=(src/'placement.py').read_text()
p=p[:p.index('coords=')]+"""coords=dict(U107=(8,8),C107=(7.5,5.25))
"""+p[p.index('def read'):]
p=p[:p.index('   assert len(list(fp.Pads()))')]+f"""   assert [fp.FindPadByNumber(str(i)).GetNetname().split('/')[-1] for i in range(1,17)]=={nets.split()!r}
"""+p[p.index('  board.Add(fp)'):]
for a,b in [('H29','H107'),('h29','h107'),('P1H-29','P1H-107')]:
 s=s.replace(a,b);p=p.replace(a,b)
exec(compile(s,'schema107','exec'),{})
exec(compile(p,'placement107','exec'),{})
