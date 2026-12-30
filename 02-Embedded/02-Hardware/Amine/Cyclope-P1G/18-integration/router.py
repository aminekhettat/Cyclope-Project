from pathlib import Path
src=Path('../06-relachement/cuivre.py').read_text()
src=src.replace('nomenclature.csv','KiCad/bom-Protege.csv').replace('KiCad/Verrou.','KiCad/Protege.').replace("'/usr/share/kicad/footprints/'+lib","('KiCad/' if lib=='Boutons' else '/usr/share/kicad/footprints/')+lib")
src=src.replace('W,H=48,32','W,H=41,20\nboard.GetDesignSettings().SetBoardThickness(mm(.8))').replace("2 if ref=='J1' else 0","0")
xy={'J1':(1.8,10),'U1':(13,10),'U2':(30,10),'U3':(20,15.8),'C5':(15.6,6),'C6':(32.6,6),'C10':(20,13),
'R1':(6,7),'C1':(6,8.6),'R8':(16,16),'R2':(18,6),'C2':(18,4.4),'D1':(20.8,6),'R3':(20.8,4.4),'D2':(21.6,8.4),'R4':(21.6,10.2),
'R5':(11,5.8),'C3':(12,2.4),'D3':(15.4,2.4),'R6':(15.4,4),
'R10':(8,3),'R11':(8,4.5),'D4':(12,14.4),'R12':(15.4,14.4),
'C7':(3,2),'C8':(3,4.4),'C9':(5,17.8),'R7':(38.6,13),'R9':(38.6,9),'C4':(38.6,10.6),
'U4':(30,16.8),'C11':(34.6,16),'R13':(25.4,16),'R14':(34.6,17.6),'U5':(37.8,4),'C12':(34,2.4),'C13':(34,4)}
src=src[:src.index('xy={')]+src[src.index('root=ET'):]
src=src.replace('81,109,171,199','51,79,136,164').replace('81,171','51,136').replace('68,75,82','43,50,57')
src=src.replace('dist=8+(3 if p[1] in (43,50,57) else 0)','dist=7+(3 if p[1] in (44,50,56) else 0)')
import random,sys
rng=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 0)
src=src.replace("p[1] not in ('/PRESS','/RELEASE'),p",'p[0]*rng.uniform(.35,2),p')
exec(open('plans.py').read())
exec(src)
