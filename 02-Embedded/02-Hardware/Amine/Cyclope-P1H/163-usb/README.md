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
