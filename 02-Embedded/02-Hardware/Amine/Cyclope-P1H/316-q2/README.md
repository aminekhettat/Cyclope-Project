# H316 · Via Q2 entre les pistes USB

**Fabrication bloquée.** [Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Fichiers et règles contrôlés](Empreintes.csv).

| Mesure | H315 | H316 |
|---|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 |
| Vias Ø 0,40 / 0,45 / 0,50 mm | 23 / 72 / 223 | 22 / 73 / 223 |
| JLCPCB, diamètre + anneau | 23 + 23 | 22 + 22 |
| PCBWay, anneau + trou à trou | 95 + 31 | 95 + 31 |

Le via Q2 passe de 0,40 à 0,45 mm en (98,429 · 77,843) mm. Le centre de REQ_IO passe en (97,580 · 78,190) mm. TP29 se décale de 48 µm à gauche pour dégager son accès. La piste SIO_D s’intercale sur In2 par un décalage progressif de 179 µm. Les axes USB restent fixes.

Le jeu Q2–USB_DP est de 77,843 − 77,400 − 0,225 − 0,065 = 0,153 mm. Le passage diagonal côté USB_DM reste proche du minimum. Vérifier les tolérances, la position du contact de test et le couplage vers USB. Les 44 signalements JLCPCB et 126 signalements PCBWay restants empêchent la libération.
