# H163 · Raccourcir la dérivation USB vers D1

La [copie Direct](Direct/Cyclope.kicad_pro) part de [H161 Bord](../161-bord/README.md). Elle supprime un via sans modifier la commande caméra. Le [témoin H162](../162-vias/README.md) reste écarté. La qualification électrique de Direct est ouverte.

## Géométrie vérifiée

Le premier passage empiétait sur D4 et court-circuitait CC2 à la masse. Voir le [rapport écarté](Rejet-CC2.json). Le passage retenu garde CC2 intact. D2 se déplace de +0,090 mm en X et −0,310 mm en Y. Contrôler la lisibilité des repères D1 et D2 sur tirage réel. Les [autres essais](Rejet-D2.json) ont révélé des conflits de [cour et masque](Rejet-Occupation.json), de [jeu](Rejet-Soie.json) et de [texte](Rejet-D4.json). Les fichiers Rejet ne décrivent pas la copie finale.

| Indicateur | H161 | H163 |
|---|---:|---:|
| Vias totaux | 319 | 318 |
| Vias USB_DP | 3 | 2 |
| Vias GND et V33 | 68 et 28 | 68 et 28 |
| Somme des pistes D+ en mm | 48,110 | 39,751 |
| Somme des pistes D− en mm | 39,747 | 39,982 |
| D+ hors plan adjacent et hors halo en mm | 29,765 | 23,797 |
| D− hors plan adjacent et hors halo en mm | 7,424 | 6,825 |

Le gain atteint 0,313 % des [vias](Vias.csv). Le via supprimé en (119,30 mm, 71,80 mm) appartenait à la branche de protection. La proximité des longueurs totales ne démontre aucun appairage temporel. La longueur utile doit suivre chaque contact de J1 jusqu’à sa résistance série. Les [projections](References.csv) écartent un disque de rayon 0,352 mm autour des vias du signal. Elles prennent In1 GND sous F.Cu et In2, et In2 V33 sous B.Cu. Un plan V33 peut exiger un retour par découplage. Cette méthode ne mesure ni impédance ni inductance.

Les [contrôles géométriques](masse.py) retrouvent le contour, les quatre couches de la carte de 1 mm et 165 implantations inchangées sur 166 depuis H161. J1, J2, J3 et l’antenne restent en place. Vérifier la garde du boîtier au-dessus de D2 et ne pas reprendre les coordonnées de pose H161. Le [budget de masse](Masse.csv) reprend H155 avec correction des surfaces de cuivre. Il néglige la variation du fût et du substrat d’un perçage. Le cas haut reste incompatible avec 50 g à environ 55,56 g.

[ERC](erc.json), parité et connexions restantes à zéro. Le [DRC initial](reference.json) conserve 39 largeurs, 45 jeux et 22 retraits en écart. Les contrôles [expérimental](experimental.json), [0,1016 mm](1016.json), [0,11 mm](110.json) et [0,11 mm avec retrait 0,30 mm](030.json) passent sur copies temporaires, sans modifier les règles du projet. Aucune autorisation de fabrication.

## Vérification électrique et décision

Le [calcul de conduction](Chemins.csv) sépare les deux orientations du connecteur et les branches. Le maillage fin est de 0,07 mm pour les signaux et 0,14 mm pour la masse, avec retour réparti également entre les quatre contacts de masse de J1. Le chemin A6–D1 passe de 77,68 à 25,67 mΩ. B6–D1 gagne aussi 52,01 mΩ. Le trajet vers R19 varie de moins de 0,01 mΩ, sous la résolution du calcul. Sur D−, les trajets vers D2 prennent environ 0,34 mΩ et le retour de D2 prend 0,77 mΩ. La variation de maillage sur D1–GND atteint 2,47 %, bien supérieure à l’effet calculé sur ce retour. **Garder Direct comme témoin et reprendre les sections autour de D2** avant toute sélection.

La [dérivation de D1](Derivation.csv) passe de 13,713 à 5,354 mm hors fûts. Les autres segments de D+ totalisent toujours 34,397 mm. Le [banc LTspice de sensibilité](Fronts.cir) place une charge idéale à la jonction et retire les pistes courtes vers J1 du tronc commun. Hypothèses exploratoires de 1 V en 2 ns, source 35 Ω, charge 45 Ω, lignes idéales 50 Ω et 6,5 ps/mm. Pour 1, 5 et 10 pF, le [franchissement à mi-hauteur](Fronts.csv) avance de 19 à 34 ps et le maximum diminue de 3,7 à 6,1 mV. Le contrôle a d’abord lu la tension seuil au lieu de l’instant AT. Les valeurs sont relues dans le même [journal](Fronts.txt). Aucune modélisation différentielle, des vias, du câble, des retours distribués ou de l’avalanche. Vérifier ces effets et les essais IEC avant de clore l’[AMDEC](AMDEC.csv).

Après remplissage, la [résistance V33 vers le module](Convergence.csv) passe de 52,071 à 50,354 mΩ. Les [144 cas](Marges.csv) conservent les 21 succès H161 contre 15 sur H155. Le [gain WROOM](Variations.csv) atteint 0,31 à 1,00 mV et les pertes V33 baissent de 0,055 à 0,483 mW. La [simulation à chaud](Recoupement.csv) retrouve au minimum 3,08385 V au WROOM, 2,70325 V sur IO, 2,69878 V sur AV et 1,47863 V au cœur. Il manque 1,75 mV à la garde IO exploratoire. Les essais de panne [H160](../160-sections/Chronologie.md) restent applicables comme alertes, sans nouvelle démonstration de séquencement.

## Reproduction

Dans une copie sans résultats 163 préexistants, exécuter sous jetable.py à priorité basse, dans l’ordre, `bash suite.sh`, `python3 cpu.py masse python3 masse.py`, `bash extraction.sh`, `bash simulation.sh`, `bash suite_front.sh`. Le [journal CPU](ChargeCPU.csv) inclut les attentes et suspensions. Le [bilan](bilan.py) vérifie que les 106 écarts concernent les mêmes objets KiCad que sur H161. Les matrices VSYS, DOVDD et AL1 restent celles des géométries conservées.
