# H164 · Renfort des protections et budget caméra

La [copie Renfort](Renfort/Cyclope.kicad_pro) dérive de [H163 Direct](../163-usb/README.md). Cinq segments de masse passent de 0,18 à 0,25 mm et deux segments de D− de 0,13 à 0,20 mm vers D2. Voir les [coordonnées exactes](Sections.csv). Le schéma, la nomenclature, les fonctions et la position des 166 empreintes restent ceux de Direct. Par rapport à H161, D2 est décalée de +90 µm en X et −310 µm en Y. Par rapport à H155, R22 a également bougé de 15 µm.

## Résultat de conduction à 20 °C

Les résistances ci-dessous sont en mΩ. Les quatre contacts de masse du connecteur partagent également le courant de test. La mesure numérique se fait entre pastilles. Le contact mécanique de la fiche et les diodes ne sont pas inclus.

| Trajet | H161 | H163 | H164 |
|---|---:|---:|---:|
| A6 vers D1 | 77,685 | 25,673 | 25,673 |
| B6 vers D1 | 73,590 | 21,578 | 21,578 |
| A7 vers D2 | 6,749 | 7,086 | 5,113 |
| B7 vers D2 | 7,715 | 8,054 | 5,937 |
| D1 vers masse J1 | 3,786 | 3,789 | 3,788 |
| D2 vers masse J1 | 8,145 | 8,916 | 7,532 |

Les calculs sur [maillage fin](USB-164-0.07.csv) et [grossier](USB-164-0.10.csv) confirment que la pénalité de H163 sur les deux côtés de D2 est résorbée. L’écart sur la masse de D1 reste inférieur à l’incertitude de maillage. Une résistance plus faible en continu ne prouve pas une protection ESD suffisante. Le déplacement allonge le chemin physique de D2. Contrôler les inductances et la tension résiduelle avant de valider la solution.

## Carte et fabrication

- [318 vias](Vias.csv) contre 319 sur H155 et H161, gain de 0,313 %. Seul USB_DP passe de trois à deux. Les 68 GND et 28 V33 sont conservés. [H162](../162-vias/README.md) n’est pas cumulé.
- [Projection sur les plans](References.csv) identique à H163. Il reste 23,80 mm hors plan adjacent et hors voisinage des vias sur D+, contre 6,82 mm sur D−. Le contrôle porte sur les axes. Il reste à qualifier le couplage et la continuité du retour.
- [ERC](erc.json), parité et connexions manquantes à zéro. [DRC initial](reference.json) à 106 écarts dont 39 largeurs, 45 jeux et 22 retraits. Zéro pour les profils [expérimental](experimental.json), [0,1016](1016.json), [0,11](110.json) et [0,11 avec retrait 0,30](030.json). Les règles de référence restent actives.
- Quatre couches, 1 mm, même contour et mêmes accès J1, J2, J3. La [masse haute estimée](Masse.csv) reste à 55,56 g, dépassement de 5,56 g. La correction de masse modélise les feuilles de cuivre, hors effet du perçage supprimé. La vérification en volume et les essais de pose restent ouverts.
