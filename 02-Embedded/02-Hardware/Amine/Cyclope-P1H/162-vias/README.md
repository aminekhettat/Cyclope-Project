# H162 · Peut-on retirer un via de CLR2_N ?

**Conserver [H161 Bord](../161-bord/README.md) comme référence.** La [copie Détour](Detour/Cyclope.kicad_pro) est un témoin. Elle enlève un via mais dégrade la continuité de la référence de CLR2_N. Cette commande intervient dans l’effacement d’une bascule d’autorisation de la caméra. La protection de cette fonction prime sur le gain de perçage.

## Recherche

Le [graphe de pistes](chercher.py) suit les chaînes sans embranchement dont les extrémités de segments coïncident avec les centres de vias. GND et V33 sont exclus pour préserver les plans et les vias thermiques. Un premier groupe revient sur la couche initiale. Un second commence et finit sur des couches différentes, en passant par une troisième. Chaque sens de ce second groupe est examiné séparément. La recherche suppose une largeur au moins égale au plus large segment remplacé, une marge de 0,152 mm sur les obstacles, 0,50 mm au bord et une fenêtre étendue de 3 mm autour des deux extrémités.

Aucun segment droit ne passe dans les [128 essais orientés](Paires.csv). Un seul passage contourné est détecté. La [recherche de via mobile](mobile.py) teste également les [38 paires à trois couches](Mobile.csv) dans un rayon de 2 mm autour de l’axe, en exigeant une zone commune libre sur toutes les couches de signaux. Elle ne trouve pas de zone admissible supérieure ou égale à 0,0005 mm². Ce criblage conservateur ne démontre pas un minimum global. Il ignore les changements de placement, les voies à largeur variable, les réseaux voisins reroutés et les extrémités décentrées. Les zones de cuivre remplies sont contrôlées après routage du candidat.

## Essai routé

L’itinéraire direct en face arrière coupe PWDN. Il faut contourner la pastille 3 de Q2. La [première géométrie](premier/030.json) échoue à 0,0961 et 0,1421 mm. Les [douze segments](essai.py) de 0,13 mm de la deuxième passent. Le via supprimé en (125,20, 76,55) mm reliait F.Cu et B.Cu. Le via en (122,55, 77,10) mm assure désormais la transition entre In2 et B.Cu. Les 166 implantations et les autres perçages sont identiques.

| Critère | H161 | H162 |
|---|---:|---:|
| Vias totaux | 319 | 318 |
| Vias CLR2_N | 6 | 5 |
| Longueur de piste CLR2_N | 32,474 mm | 38,855 mm |
| Hors plan adjacent, hors voisinage des vias | 6,710 mm | 15,137 mm |
| DRC de référence | 106 | [106](reference.json) |
| ERC et connexions restantes | 0 | [0](erc.json) |
| Profil 0,11 mm avec retrait 0,30 mm | 0 | [0](030.json) |

Le [gain par réseau](Vias.csv) représente 16,67 % sur CLR2_N et 0,31 % de l’ensemble. La [projection des axes](Axes.csv) retire une zone de rayon 0,352 mm autour des transitions du même signal. La longueur restant sans plan adjacent augmente de 8,427 mm. Le calcul utilise In1 GND comme référence de F.Cu et In2, et In2 V33 comme référence du dos. V33 ne remplace une référence de masse en haute fréquence que sous conditions de découplage. Ce critère géométrique ne mesure pas directement l’impédance ou le couplage réel. Les [autres signaux contrôlés](References.csv) ont les mêmes résultats sur les deux cartes.

## Vérification électrique

Les extractions [H161](CLR-161-0.04.csv) et [H162](CLR-162-0.04.csv) entre U110.4 et U601.13 donnent 140,10 et 162,07 mΩ à 20 °C. La différence entre maillages de 40 et 80 µm est inférieure à 0,33 %. À 1 mA efficace imposé et 70 °C sur le cuivre, les pertes illustratives passent de 0,168 à 0,194 µW. Ce courant n’est pas une mesure de la consommation de l’entrée. Le critère de rejet est la continuité de référence. Une qualification dynamique exigerait les fronts réels et une mesure au plus près de U601.13.

Sur les 17 réseaux de puissance et retours comparés après remplissage, seul le plan de masse change, avec 0,368 mm² de différence symétrique. [Deux maillages](Convergence.csv) vérifient les treize ports de masse. Les [144 cas statiques](Marges.csv) conservent leurs verdicts, dont 21 favorables, contre 15 sur H155. Les [variations](Variations.csv) calculées restent sous la résolution utile du solveur. La variation de dissipation de GND est inférieure à 0,000033 mW en valeur absolue. La température du boîtier n’est pas déduite de ce résultat.

Le [contre-calcul LTspice](R162.txt) sur le [banc de plateau](R162.cir) donne [2,70325 V](Recoupement.csv) au minimum sur l’IO. Ce banc contrôle les effets du plan de masse sur l’alimentation. Il ne valide pas les fronts de CLR2_N. Conserver les réserves de [H160](../160-sections/Chronologie.md) et les [risques ouverts](AMDEC.csv). Aucune fabrication ou mise sous tension.

## Reproduction

Dans une copie de travail sans matrices 162 préexistantes, utiliser jetable.py à priorité basse et dans l’ordre les commandes suivantes.

1. Lancer `python3 cpu.py recherche python3 chercher.py` puis `python3 cpu.py mobile python3 mobile.py`. Les scripts local.py, interne.py et long.py donnent les listes de voisins.
2. Exécuter `bash suite.sh`. Le premier essai de génération a confondu un via avec une piste de face. L’API SWIG a ensuite échoué lors du retrait des objets. La méthode conservée remplace précisément quatre objets identifiés par UUID sur copie, recharge celle-ci dans KiCad, remplit les plans et contrôle la relecture dans un autre processus. Les [rapports du premier détour](premier/030.json) restent séparés.
3. Exécuter `bash extraction.sh`, puis `bash simulation.sh` et enfin `python3 cpu.py bilan python3 bilan.py`. Le [journal](ChargeCPU.csv) trace les admissions, les échecs précédents et la surveillance. Le [bilan](bilan.py) contrôle les identifiants des écarts de référence, la parité, les profils expérimentaux et les scénarios électriques.
