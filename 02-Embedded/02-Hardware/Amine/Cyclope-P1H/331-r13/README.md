# H331 · SCK entre R13 et la commande ARM38

[Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Fichiers et règles vérifiés](Empreintes.csv).

La copie repart de H330. Le déplacement de R113 exige de libérer la zone de USB_DM en face arrière. L’étude [H320](../320-usb/README.md) fournit le passage testé entre Q2, SCK et RESETB. Sa réutilisation permet ici de dégager un via SCK de 0,45 mm près de R13 et de préparer le passage de BOOT. La découpe de Q2 change l’identité du segment en contact avec le via supérieur. Contrôler le chemin cuivre complet et les longueurs des deux branches USB sur la carte retenue.

| Essai | Anomalies projet | Point limitant |
|---|---:|---|
| [1](essai1/ecarts.txt) | 13 | La translation de R113 intercepte USB_DM. Rejet pour court-circuit. |
| [2](essai2/ecarts.txt) | 9 | L’écartement de la paire USB impose de déplacer R5 et ses vias. Les vias interceptent REQ_IO. Rejet. |
| [3](essai3/ecarts.txt) | 2 | Les deux courts-circuits ont disparu. La garde de TP13 et celle du via de masse près de RESETB restent insuffisantes. |
| [4](ecarts.txt) | 0 | Déplacement du via Q2 et reprise du segment RESETB au droit du via de masse. |

R113 remonte de 420 µm et R13 de 210 µm. R5 remonte de 405 µm et se décale de 50 µm vers la gauche. Les vias de GND, VLOGIC, Q2, RESETB et GATE_PWDN conservent leurs diamètres. Le nouveau trajet de la paire USB modifie la séparation et la longueur des branches. Mesurer la dissymétrie géométrique et conserver une vérification d’intégrité du signal avant validation.

| Contrôle | H330 | H331 |
|---|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 |
| JLCPCB, diamètre + anneau | 4 + 4 | 3 + 3 |
| PCBWay, anneau + trou à trou | 95 + 38 | 95 + 36 |

**Fabrication bloquée.** Les trois vias à traiter sont BOOT, ESP_EN et RUN.
