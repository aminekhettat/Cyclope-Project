"""Feuille différentielle H109, le transistor Q601 de H60 reste externe à cette projection."""
from pathlib import Path
import shutil,pcbnew as k
src=Path('../29-isolation')
dst=Path('KiCad')
lib=dst/'Cyclope.pretty';lib.mkdir(parents=True,exist_ok=True)
for f in ('fp-lib-table','DVP.kicad_pro'):shutil.copy(src/'KiCad'/f,dst)
s=(src/'schema.py').read_text()
s=s[:s.index('text(19,18')]+"""text(19,18,'CYCLOPE   /   GEN 3      •      H109      •      Maintien local de RESETB',2.8)
text(19,29,'J0 représente les interfaces du banc. Projection sur carte unique pour comparaison. Ne pas fabriquer.')
component('J0','INTERFACES','','','',63.5,55.88,'DOVDD GND EN_CORE Q2 KILL_LOCAL','DOVDD GND EN_CORE Q2 KILL_LOCAL','ppooi')
place('U109','C205992','Package_TO_SOT_SMD:SOT-353_SC-70-5',190.5,55.88,'Q2 EN_CORE GND KILL_LOCAL DOVDD','A B GND Y VCC','iivov')
rc('C109','C1525','100n',299.72,55.88,'DOVDD GND')
rc('R109','C25900','4k7',190.5,101.6,'Q2 GND')
text(19,135,'Q2 est la sortie directe de la deuxième bascule U601. Déconnecter sa sortie complémentaire de Q601 pour cet essai.')
text(19,146,'KILL_LOCAL pilote la grille du transistor de reset Q601. Les rappels EN_CORE et RESETB restent sur les feuilles de référence.')
text(19,157,'Le filtre RC est écarté de cette projection. Un seul maintien par GPIO12 ne garantit pas la continuité du reset.')
"""+s[s.index('out=Path('):]
p=(src/'placement.py').read_text()
p=p[:p.index('coords=')]+"""coords=dict(U109=(8,8),C109=(8.8,6),R109=(7.1,10))
"""+p[p.index('def read'):]
p=p[:p.index('   assert len(list(fp.Pads()))')]+"""   assert [fp.FindPadByNumber(str(i)).GetNetname().split('/')[-1] for i in range(1,6)]==['Q2','EN_CORE','GND','KILL_LOCAL','DOVDD']
"""+p[p.index('  board.Add(fp)'):]
for a,b in [('H29','H109'),('h29','h109'),('P1H-29','P1H-109')]:
 s=s.replace(a,b);p=p.replace(a,b)
exec(compile(s,'schema109','exec'),{})
exec(compile(p,'placement109','exec'),{})
