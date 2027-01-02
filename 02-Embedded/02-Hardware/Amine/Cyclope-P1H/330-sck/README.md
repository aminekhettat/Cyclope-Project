# H330 · Passage de SCK et CHGLED au droit de C2

[Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Fichiers et règles vérifiés](Empreintes.csv).

Sur copie de H329, les vias SCK et CHGLED passent à 0,45 mm avec perçage maintenu à 0,20 mm. La proximité de SW1 impose de dégager les deux faces. Les vias CC2, PWDN et GND voisins changent également de position. C2 remonte de 35 µm, C25 se déplace vers le bas et la gauche et C30 vers la gauche. Les largeurs de piste sont maintenues.

| Essai | Anomalies projet | Point limitant |
|---|---:|---|
| [1](essai1/ecarts.txt) | 11 | Les deux vias élargis ne suffisent pas à dégager les retours, la commande PWDN et CC2. |
| [2](essai2/ecarts.txt) | 8 | La translation du via CC2 impose de décaler C30 et sa piste de masse voisine. |
| [3](essai3/ecarts.txt) | 5 | Le déplacement latéral seul de C30 réduit la garde au via AL2. La piste de masse passe près de R1. |
| [4](essai4/ecarts.txt) | 2 | Les distances cuivre passent. Le contour de C30 chevauche C31 et le repère chevauche C20. |
| [5](ecarts.txt) | 0 | Translation de C30 de 140 µm vers la gauche et de 40 µm vers le bas. Le repère reste en place. Les vias AL2 et IRQ gardent leur diamètre de 0,50 mm. |

La position de C25 évolue de 125 µm vers la gauche et de 185 µm vers le bas. R1 descend de 45 µm. Le retour de C30 et la boucle de référence du PMIC nécessitent une nouvelle évaluation électrique. Tenir compte du déplacement du via CC2 adjacent et de la proximité des branches CHGLED et SCK.

| Contrôle | H329 | H330 |
|---|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 |
| JLCPCB, diamètre + anneau | 6 + 6 | 4 + 4 |
| PCBWay, anneau + trou à trou | 95 + 35 | 95 + 38 |

**Fabrication bloquée.** Il reste quatre vias hors profil JLCPCB. Le profil de comparaison PCBWay relève trois distances entre perçages supplémentaires.
