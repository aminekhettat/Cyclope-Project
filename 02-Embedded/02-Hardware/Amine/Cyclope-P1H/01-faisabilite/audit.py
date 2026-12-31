"""Comparer les codes achetés et les volumes de référence sans toucher aux originaux."""
import csv,collections,pathlib
from pathlib import Path
import pcbnew as k
def lire(f):
 with open(f,encoding='utf-8-sig') as h:return list(csv.reader(h,delimiter=';'))[1:]
def save(f,header,rows):
 with open(f,'w') as h:
  w=csv.writer(h,delimiter=';',lineterminator='\n');w.writerow(header);w.writerows(rows)
ref=lire('../../Cyclope-P1F/Documents-R3/05-Composants.csv')
g=lire('../../Cyclope-P1G/90-fronts/ensemble.csv')
e=collections.Counter(x[3] for x in ref if x[3].startswith('C') and x[3][1:].isdigit())
assert (len(e),sum(e.values()),len(g),sum(int(r[2]) for r in g))==(34,84,66,208)
base={x[4]:x for x in lire('../../Cyclope-P1E/Dossier/Catalogue.csv') if x[4]}
prix={x[2]:x[8] for x in lire(Path.home()/'Documents/Codex-Tour/Cyclope-Couts-P1/Composants.csv') if len(x)>8}
save('base.csv',['Code','MPN','Quantité','Repères','Bloc','Précommande historique P1E','USD indicatif pièce à 100 cartes, étude P1','Décision initiale'],[[c,base[c][3],e[c],' '.join(r[0] for r in ref if r[3]==c),' '.join(sorted(set(r[5] for r in ref if r[3]==c))),base[c][5],prix.get(c,'ND'),'Point de départ à requalifier'] for c in sorted(e)])
def scene(f):return {r[0]:list(map(float,r[1:7])) for r in lire(f)}
a=scene('Cyclope-P1.csv');b=scene('Integration.csv')
for n in ('Carte','Flanc','Flanc.001','J1','J2','U4 antenne','Fond','Chant','Talon'):assert a[n]==b[n]
assert b['Carte']==[9,51,3.3,4.3,-12,7]
assert b['Flanc'][1]-b['Flanc'][0]==100 and b['Flanc.001'][3]-b['Flanc'][2]==16 and b['Chant'][5]-b['Fond'][4]==29
board=k.LoadBoard('../../Cyclope-P1E/Dossier/P1A.kicad_pcb')
assert board.GetCopperLayerCount()==4
edges=[(k.ToMM(t.GetStart()),k.ToMM(t.GetEnd())) for t in board.GetDrawings() if t.GetLayer()==k.Edge_Cuts]
assert len(edges)==8 and any(set(l)=={(89.,83.5),(107.,83.5)} for l in edges)
points={t.GetReference():k.ToMM(t.GetPosition()) for t in board.GetFootprints()}
for r in lire('../../Cyclope-P1E/Dossier/Implantation.csv'):
 x,y=points[r[0]]
 assert abs(x-70-float(r[3]))<.01 and abs(70-y-float(r[4]))<.01,r
out=[]
def jeu(desc,d,statut='Nominal, tolérances absentes'):
 out.append([desc,round(d,4),statut if d>0 else 'Contact ou recouvrement à examiner'])
for obj,i,f,j in [('LP112442 nominal',0,'Carte',1),('Talon',0,'LP112442 nominal',1),('LP112442 nominal',4,'Fond.001',5),('Chant',4,'LP112442 nominal',5),('CTN hypothèse',2,'Flanc',3),('TS trajet indicatif',2,'Flanc',3),('Chant',4,'U4 antenne',5),('Flanc.001',2,'J1',3),('Flanc.001',2,'J2',3),('Flanc.001',2,'SW1',3),('Carte',4,'Fond',5),('CAM1 verre',0,'Face',0),('Cadre.001',2,'CAM1 support',3)]:
 jeu(obj+' / '+f,b[obj][i]-b[f][j])
jeu('P1E languette / fond',70-max(p[1] for l in edges for p in l)-b['Fond'][5])
jeu('J1 retrait depuis extérieur bas',b['J1'][4]-b['Fond'][4])
jeu('CAM1 contacts / J2 suivant Y',b['CAM1 contacts'][2]-b['J2'][3])
save('jeux.csv',['Interface ou cote','mm','Interprétation'],out)
