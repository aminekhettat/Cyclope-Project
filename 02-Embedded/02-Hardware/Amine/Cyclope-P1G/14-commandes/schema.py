"""Carte de commande. Trois entrées actives basses."""
from pathlib import Path
src=Path('../06-relachement/schema.py').read_text().replace('F7','F8').replace('/f7/','/f8/').replace('Verrou','Touches')
src=src.replace("'D':1.3","'D':1.3,'S':1.8").replace("if ref[0]=='C':g=line", "if ref[0]=='S':g=line([(-1.8,0),(1.6,1.3)])+line([(1.8,0),(1.8,.4)])\n  elif ref[0]=='C':g=line")
src=src.replace('(in_bom yes)','(in_bom {"no" if ref=="J1" else "yes"})')
exec(src[:src.index('text(20,18,')])
text(20,20,'CYCLOPE   /   GEN 3      •      F8    COMMANDE SUPÉRIEURE',2.8)
text(20,30,'Banc de commande détachable   •   3 contacts secs   •   Retour de masse intercalé   •   Pas de liaison à une alimentation',1.8)
component('J1','FAISCEAU','Boutons:Ruban6','','Cuivre PCB',55.88,83.82,'PB GND BTN2 GND BTN3 GND','PB GND MENU GND SEL GND','xxxxxx')
for j,(n,label) in enumerate([('PB','Marche'),('BTN2','Menu'),('BTN3','Sélection')]):
 x=144.78+86.36*j
 text(x-25,54,str(j+1)+'    '+label)
 m='KEY'+str(j+1)
 component('SW'+str(j+1),'KMR232NGULCLFS','Button_Switch_SMD:SW_Push_1P1T_NO_CK_KMR2','C221681','KMR232NGULCLFS',x,78.74,m+' GND')
 component('D'+str(j+1),'TPD1E10B06','Boutons:DPY0002','C48260','TPD1E10B06DPYR',x,111.76,m+' GND')
 component('R'+str(j+1),'1k','Resistor_SMD:R_0402_1005Metric','C11702','0402WGF1001TCE',x,144.78,n+' '+m)
text(20,194,'Côté carte principale   •   PB vers le domaine permanent, BTN2 et BTN3 vers les entrées 3,3 V. Conserver les protections à la réception.')
text(20,206,'Ne pas câbler PB en parallèle avec PWRON du gestionnaire. Vérifier la libération du contact et la course sous membrane.')
text(20,218,'D1 à D3 bidirectionnelles. Tester les deux polarités et la perte de masse. J1 est une zone de soudure, pas un composant acheté.')
s='(footprint "Ruban6"(version 20240108)(generator "pcbnew")(layer "F.Cu")(attr smd exclude_from_pos_files exclude_from_bom)'
for i in range(6):s+=f'(pad "{i+1}" smd roundrect(at 0 {(i-2.5)*1.12:.3f})(size 1.6 .72)(layers "F.Cu" "F.Mask")(roundrect_rratio .12))'
Path('KiCad/Boutons.pretty/Ruban6.kicad_mod').write_text(s+')')
exec(src[src.index('out=Path'):].replace('P1G-06','P1G-14'))
