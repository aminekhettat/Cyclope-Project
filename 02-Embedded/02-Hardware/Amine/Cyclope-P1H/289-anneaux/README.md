# H289 · Ajustement des 318 vias sans déplacement de composant

[Carte KiCad](Correction/Cyclope.kicad_pcb) · [Projet](Correction/Cyclope.kicad_pro) · [ERC](test-reports/ERC.json) · [DRC projet](test-reports/Projet.json) · [JLCPCB](test-reports/JLCPCB.json) · [PCBWay](test-reports/PCBWay.json) · [Empreintes SHA-256](Empreintes.csv).

**Fabrication bloquée.** Les 57 écarts projet de H288 sont inchangés par identifiants. Le nouveau cuivre réduit deux familles de défauts de perçage PCBWay et le nombre réel de vias sous les seuils de couronne. Toujours zéro erreur ERC, zéro connexion ouverte et zéro divergence schéma-carte. Les deux zones ont été recalculées avant contrôle des trois profils. La sérigraphie de cette copie porte encore le nom du témoin H288.

| Contrôle | H288 | H289 |
|---|---:|---:|
| Projet, isolement et bord | 38 + 19 | 38 + 19 |
| JLCPCB, isolement | 48 | 48 |
| JLCPCB, diamètre et couronne | 199 + 199 plafonnés | 105 + 105 |
| JLCPCB, total KiCad | 446 | 258 |
| PCBWay, isolement | 54 | 54 |
| PCBWay, trou et cuivre | 46 | 25 |
| PCBWay, entre trous | 85 | 66 |
| PCBWay, couronne | 199 plafonnés | 199 plafonnés |
| PCBWay, total KiCad | 384 | 344 |

## Vérifier le gain réel

Le [solveur](placement.py) traite 28 576 inégalités locales, 2 039 variables dont deux décisions de diamètre par via et des écarts pénalisés sur les défauts de perçage préexistants. Chaque centre peut se déplacer de 0,11 mm par axe avec une somme absolue maximale de 0,14 mm. Le premier calcul a donné [quatre violations près des trous de J1](Premier.json). Après séparation du cuivre et des trous non métallisés, le [deuxième essai](essai2/Comparaison.csv) laissait un rapprochement entre deux perçages relevé deux fois. La dernière version contraint aussi la distance trou à trou. Le résultat optimal du [journal](Solveur.txt) concerne seulement ce problème local, avec les axes de piste fixes. L’affinité CPU est imposée par le superviseur, y compris si SciPy transmet directement le paramètre de nombre de fils à HiGHS.

Sur les [318 vias](Vias.csv) percés à 0,20 mm, 245 centres se déplacent. Il reste 105 diamètres de 0,40 mm. 102 passent à 0,45 mm et 111 à 0,50 mm. Les couronnes nominales inférieures à 0,125 mm passent donc de 318 à 105 et celles inférieures à 0,150 mm de 318 à 207. Les ajouts ou retraits individuels d’un [compteur plafonné](Comparaison.csv) ne représentent pas le nombre de nouveaux défauts.

Les [839 intersections initiales](Contacts.csv) entre pistes et disques de vias du même réseau sont conservées. Les 863 intersections finales comprennent des tangences avec des segments voisins. Pour 65, le segment ne passe pas par le disque sur son axe. Le recouvrement projeté peut descendre à 0,00068 mm. Ce comptage ne démontre ni la tenue de chaque départ ni la résistance de contact. Vérifier les étranglements par branche avant sélection. Le [cuivre rempli](Plans.csv) perd 15,20 mm² en In1 et 17,79 mm² en In2. La masse reste en un seul îlot. Le rail V33 reste en deux îlots sur In2. La validation des marges électriques est différée conformément à la priorité de correction.

Depuis le dossier de travail sur une nouvelle copie, lancer `bash suite.sh` via jetable.py. Le [contrôle final](verification.py) doit rester bloquant sur la carte actuelle. Les essais rejetés ne remplacent pas les quatre rapports de la révision retenue.
