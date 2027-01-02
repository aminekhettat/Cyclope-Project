# H305 · Dégagement des anneaux par déplacement de passifs

**Fabrication bloquée.** [Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Fichiers et règles contrôlés](Empreintes.csv).

| Mesure | H304 | H305 |
|---|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 |
| Vias Ø 0,40 / 0,45 / 0,50 mm | 36 / 68 / 214 | 32 / 72 / 214 |
| JLCPCB, diamètre + anneau | 36 + 36 | 32 + 32 |
| PCBWay, anneau + trou à trou + trou à piste | 104 + 34 + 6 | 104 + 33 + 1 |
| JLCPCB / PCBWay | 72 / 144 | 64 / 138 |

Le déplacement autorisé reste inférieur à 65 µm par axe pour seize passifs. Voir [déplacements](Resultat.txt) et [comparaison avec H227](Comparaison.txt). L’unique isolement trou–piste PCBWay résiduel concerne SCK face à BAT sur In2 avec 252 µm pour 254 µm requis.

Les 878 contacts initiaux sont conservés sur 879 recensés. Sur chaque carte, [passages.py](passages.py) contrôle les 65 recouvrements inférieurs à 80 µm. Il réunit les pistes explicites de la couche et le cuivre de l’anneau percé dans un rayon de 0,85 mm. Après érosion de 40 µm par bord, la piste reste reliée à l’anneau dans les 65 cas, y compris le contact V33 de 0,469 µm. [Avant](PassagesAvant.csv) · [Après](PassagesApres.csv). Cette vérification nominale ne quantifie ni échauffement ni tolérances de perçage. GND In1 reste en une partie et V33 In2 en deux.
