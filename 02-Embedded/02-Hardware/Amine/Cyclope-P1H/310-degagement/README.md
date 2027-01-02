# H310 · Dégagement de GND et EN_SENSE

[Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Fichiers et règles contrôlés](Empreintes.csv).

La base est [H308](../308-centres/README.md). Les diamètres GND près de U4 et EN_SENSE près de C27 passent de 0,40 à 0,45 mm à trou constant. Le coude AL1 change de position en conservant les largeurs de 0,52, 0,18 et 0,13 mm. C27 se décale de 9 µm à gauche et de 8 µm vers le bas.

| Essai | Défaut rencontré |
|---|---|
| [1](essai1/ecarts.txt) | Cinq isolements autour de R37 et C27 |
| [2](essai2/ecarts.txt) et [3](essai3/ecarts.txt) | PWROK trop près du via PWRON |
| [4](essai4/test-reports/PCBWay.json) | Projet conforme, distance EN_SENSE–V33 ramenée à 0,4768 mm |
| [5](essai5/ecarts.txt) | Le déplacement de V33 empiète sur EN_SENSE |
| [6](essai6/ecarts.txt) | Le déplacement de la branche entière touche RUN et la masse |

La septième passe limite le déplacement de 52 µm au début de la branche EN_SENSE. Les 33 écarts de distance entre trous de H308 subsistent sur PCBWay. Aucun écart supplémentaire ne vient de la paire EN_SENSE–V33.

| Contrôle | H308 | H310 |
|---|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 |
| JLCPCB, diamètre + anneau | 30 + 30 | 28 + 28 |
| PCBWay, anneau + trou à trou | 99 + 33 | 99 + 33 |
| JLCPCB / PCBWay | 60 / 132 | 56 / 132 |

**Fabrication bloquée.** Contrôler les tolérances sur C27 et les pertes dans AL1 sur la révision retenue.
