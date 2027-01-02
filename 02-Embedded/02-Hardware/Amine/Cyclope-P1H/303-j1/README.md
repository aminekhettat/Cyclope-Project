# H303 · Passage des signaux près de la fixation USB

[Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Contrôles KiCad](test-reports/) · [Fichiers et règles contrôlés](Empreintes.csv).

La copie conserve J1, les boutons, le contour, le module et les axes USB de H302. Le déplacement de R10 de 23 µm vers la gauche libère le passage du retour FB. Le tracé de V33 sur In2 est décalé de 14 µm. ESP_EN et SDA contournent le blindage à droite. Un court segment explicite relie les deux extrémités de SDA qui se recouvraient par leurs extrémités arrondies. Deux vias de RESETB accompagnent les changements.

Le [premier essai](essai1/ecarts.txt) réduisait le jeu SDA–RESETB à 144,4 µm pour 150 µm exigés. La seconde passe décale le via de 11,314 µm vers la droite. Vérifier les marges réelles de production et le couplage FB sur le routage final.

| Contrôle | H302 | H303 |
|---|---:|---:|
| DRC projet, ouvertures et parité | 0 | 0 |
| ERC | 0 | 0 |
| Isolements cuivre communs | 6 | 0 |
| JLCPCB | 106 | 100 |
| PCBWay | 180 | 174 |

**Fabrication bloquée.** JLCPCB signale deux fois chacun des 50 vias de 0,40 mm pour diamètre et anneau. PCBWay signale 131 anneaux, 37 espacements de trous et 6 isolements de trous.
