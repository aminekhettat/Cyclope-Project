# H304 · Anneaux de vias à perçage constant

**Fabrication bloquée.** [Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Fichiers et règles contrôlés](Empreintes.csv).

| Mesure | H303 | H304 |
|---|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 |
| Vias Ø 0,40 / 0,45 / 0,50 mm | 50 / 81 / 187 | 36 / 68 / 214 |
| JLCPCB, diamètre + anneau | 50 + 50 | 36 + 36 |
| JLCPCB, total | 100 | 72 |
| PCBWay, anneau + trou à trou + trou à piste | 131 + 37 + 6 | 104 + 34 + 6 |
| PCBWay, total | 174 | 144 |

Les 318 vias conservent leur perçage de 0,20 mm. La programmation mixte autorise un déplacement borné des extrémités de pistes par rapport aux vias et favorise en priorité les diamètres de 0,45 mm. Les axes BAT et USB sont figés. Le résultat optimal du solveur concerne uniquement ce modèle linéarisé.

[Voisins](Voisins.csv) indique l’obstacle géométrique à un élargissement de 50 µm à centre constant. Les écarts négatifs sont exprimés en µm. Ce diagnostic local ignore les plans et les règles spéciales. Les contrôles KiCad restent nécessaires après tout déplacement.

Les 875 contacts géométriques initiaux sont conservés sur 878 recensés. Le recouvrement minimum de 0,47 µm doit être examiné pour distinguer les contacts périphériques des liaisons utiles. Le GND In1 reste d’un seul tenant à 836,24 mm². V33 In2 reste en deux parties à 362,21 mm². [Comparaison à H227](Comparaison.txt) et [surfaces avant et après](Plans.csv). La section utile et les retours électriques restent à qualifier.
