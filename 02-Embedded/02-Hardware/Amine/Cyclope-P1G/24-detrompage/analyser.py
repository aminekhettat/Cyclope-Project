import csv,math,itertools,pcbnew as k,sys
sys.path.insert(0,'../05-verrou')
from resultats import lire
def save(file,cols,rows):
 with open(file+'.csv','w') as f:
  w=csv.writer(f,delimiter=';');w.writerow(cols.split());w.writerows(rows)
m=lire('erreur24',90)
save('erreur',' '.join(m[0]),[list(r.values()) for r in m])
print([(i,max(round(x['courant'],4) for x in m if int(x['cas'])==i),max(round(x['perte'],4) for x in m if int(x['cas'])==i)) for i in range(5)])
pads=[]
for tag,file,half in [('V','KiCad/Protege',10),('T','../21-humidite/KiCad/Limite/Touches',4)]:
 b=k.LoadBoard(file+'.kicad_pcb')
 for p in b.FindFootprintByReference('J1').Pads():
  v=p.GetPosition();s=p.GetSize()
  pads.append([tag,p.GetNumber(),p.GetNetname().lstrip('/'),round(v.x/1e6-100,3),round(v.y/1e6-80-half,3),s.x/1e6,s.y/1e6])
save('plages','carte broche net x y dx dy',pads)
posts={'T':[(-7,-4.65),(-1.5,-4.65),(-2.8,4.65)],'V':[(-7,6.35),(-1.5,6.35),(-4.9,-6.35)]}
save('pions','carte x y',[[tag,*p] for tag,li in posts.items() for p in li])
tests=[]
for a,b,inverse in itertools.product(posts,posts,[False,True]):
 pins=posts[a]
 holes=[(x,-y if inverse else y) for x,y in posts[b]]
 # Translation libre, orientation imposée par les fils perpendiculaires au chant.
 def resid(q):
  dx,dy=zip(*[(u-x,v-y) for (x,y),(u,v) in zip(pins,q)])
  return max(max(dx)-min(dx),max(dy)-min(dy))/2
 minimum=min(map(resid,itertools.permutations(holes)))
 intended=a==b and not inverse
 assert (minimum<=.13)==intended
 tests.append([a,b,inverse,round(minimum,3),intended])
save('assemblage','support faisceau retourne ecart_min_mm admis',tests)
print(tests)
# Comparaison des longueurs des côtés, indépendante de la rotation et de la translation.
def longueurs(p):return sorted(math.dist(x,y) for x,y in itertools.combinations(p,2))
diff=max(abs(a-b) for a,b in zip(longueurs(posts['V']),longueurs(posts['T'])))
assert diff>2*.13
print('Différence des longueurs',diff)
for tag,expected in [('V',['SYS','GND','MR_N','PB','EN','ARM']),('T',['PB','GND','BTN2','GND','BTN3','GND'])]:
 real=[x for x in pads if x[0]==tag]
 assert [x[2] for x in real]==expected
 assert all(abs(y-p[4])>1.0 for _,y in posts[tag] for p in real)
# Le décalage résiduel cumulé et la largeur du conducteur doivent rester dans la plage.
marges=[]
for outil,jeu,guide,brin,angle in itertools.product([.03,.06],[.07,.09],[.04,.08],[.24,.30],[0,.5,1.]):
 marge=.36-(outil+jeu+guide+brin/2+2.3*math.sin(math.radians(angle)))
 marges.append([outil,jeu,guide,brin,angle,round(marge,5),marge>=0])
save('tolerances','placement_PCB decalage_peigne decalage_fil largeur_fil angle_deg marge_mm contenu',marges)
print(sum(r[-1] for r in marges),len(marges),min(x[-2] for x in marges))
# Contrôle hors tension du faisceau préformé, avant montage, sans les cartes.
# Chaque conducteur est excité séparément à faible énergie, les autres laissés en haute impédance.
# Les six retours du banc sont distincts même si les masses seront réunies sur le produit.
fiches=[];toutes=[]
for tag in posts:
 real=[p for p in pads if p[0]==tag]
 for i,p in enumerate(real):
  fiches.append([tag,p[1],p[2],p[1],' '.join(q[1] for q in real if q!=p),'','',''])
 for permutation in itertools.permutations(range(6)):
  faults=[real[i][1] for i,j in enumerate(permutation) if i!=j]
  toutes.append([tag,''.join(str(i+1) for i in permutation),len(faults),' '.join(faults)])
assert sum(r[2]==0 for r in toutes)==2
save('modele-controle','faisceau entree reseau sortie_attendue sorties_isolees resistance_ohm isolation_Mohm visa',fiches)
save('permutations','faisceau permutation erreurs voies',toutes)
selection=[x for x in marges if x[0]<=.03 and x[1]<=.09 and x[2]<=.04 and x[3]<=.24 and x[4]<=.5]
assert len(selection)==4 and min(x[-2] for x in selection)>.059
print('Jeu minimal sous sélection',min(x[-2] for x in selection))
# La cassette a la même largeur pour les deux câbles. Vérifier qu’aucun pion ne peut passer à côté.
for x,y in itertools.chain.from_iterable(posts.values()):
 assert -8.5+.51+.20 < x < -.5-.51-.20
 assert abs(y)+.51+.20<7.45
