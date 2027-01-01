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
fp.SetLibDescription('TI RSV0016A TMUX1574, motif cuivre selon exemple fabricant')
for pad in fp.Pads():
 i=int(pad.GetNumber());j=(i-1)//4
 a=-.6+.4*((i-1)%4)
 x,y=[(-.8,a),(a,1.2),(.8,-a),(-a,-1.2)][j]
 l=.7 if i==1 else .6
 pad.SetPosition(k.VECTOR2I_MM(x,y))
 pad.SetSize(k.VECTOR2I_MM(*((.2,l) if j%2 else (l,.2))))
k.PCB_IO_KICAD_SEXPR().FootprintSave(str(lib.resolve()),fp)
nets='GPIO14 SIOD SIOC GPIO21 SIOC GND RESETB GPIO12 GND PWDN_Q GPIO13 PWDN_Q RUN_N SYS SEL SIOD'
s=(src/'schema.py').read_text()
s=s[:s.index('text(19,18')]+f"""text(19,18,'CYCLOPE   /   GEN 3      •      H108      •      Comparaison des rails et isolation OV3660',2.8)
text(19,29,'J0 représente les interfaces du banc. Projection sur carte unique pour comparaison. Ne pas fabriquer.')
component('J0','INTERFACES','','','',63.5,55.88,'SYS GND RUN_N GPIO14 GPIO21 GPIO12 GPIO13 SIOD SIOC RESETB PWDN_Q V33 DOVDD','SYS GND RUN_N GPIO14 GPIO21 GPIO12 GPIO13 SIOD SIOC RESETB PWDN_Q V33 DOVDD','ppoxxxxxxxxpp')
place('U107','C2673120','Cyclope:RSV0016A',190.5,55.88,'{nets}','S1B D1 S2A S2B D2 GND D3 S3B S3A D4 S4B S4A EN_N VDD SEL S1A','xxxxxvxxvxxxivix')
place('U108','C193688','Package_TO_SOT_SMD:SOT-353_SC-70-5',304.8,55.88,'SEL GND VPLUS VMOINS SYS','OUT VEE IN+ IN- VCC','oviiv')
rc('C107','C1525','100n',190.5,119.38,'SYS GND')
rc('C108','C1525','100n',304.8,119.38,'SYS GND')
rc('R1081','C190095','10k',63.5,147.32,'V33 VPLUS')
rc('R1082','C190095','10k',63.5,172.72,'VPLUS GND')
rc('R1083','C190095','10k',190.5,147.32,'DOVDD VMOINS')
rc('R1084','C190095','10k',190.5,172.72,'VMOINS GND')
text(19,207,'RUN_N provient du complément de RUN sur U601. Les rappels restent côté capteur. PWDN_Q rejoint Q601.')
text(19,218,'S1A, S2A et S4A reviennent sur leur commun. Le retour des rails sans nouvelle autorisation reste à prévenir.')
"""+s[s.index('out=Path('):]
p=(src/'placement.py').read_text()
p=p[:p.index('coords=')]+"""coords=dict(U107=(8,8),C107=(8.5,5.25),U108=(13,8),C108=(13.8,5.6),R1081=(11.5,10.3),R1082=(11.5,11.6),R1083=(14,10.3),R1084=(14,11.6))
"""+p[p.index('def read'):]
p=p[:p.index('   assert len(list(fp.Pads()))')]+f"""   check={nets.split()!r} if ref=='U107' else ['SEL','GND','VPLUS','VMOINS','SYS']
   assert [fp.FindPadByNumber(str(i)).GetNetname().split('/')[-1] for i in range(1,len(check)+1)]==check
"""+p[p.index('  board.Add(fp)'):]
for a,b in [('H29','H108'),('h29','h108'),('P1H-29','P1H-108')]:
 s=s.replace(a,b);p=p.replace(a,b)
exec(compile(s,'schema108','exec'),{})
exec(compile(p,'placement108','exec'),{})
