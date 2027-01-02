# H319 · Passage de SIO_C entre U4 et BAT

[Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Fichiers et règles contrôlés](Empreintes.csv).

Le diamètre de SIO_C passe de 0,40 à 0,45 mm avec un déplacement de 34 µm vers la droite. R21 remonte de 20 µm et le coude de GPIO44 se déplace de 50 µm vers la droite. La branche BAT de 0,28 mm descend de 40 µm. Sa longueur passe de 1,205 à 1,315 mm. Les sections de 0,48 et 0,64 mm adjacentes changent également de longueur. Recalculer les pertes de cette branche avant décision.

| Contrôle | H318 | H319 |
|---|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 |
| JLCPCB, diamètre + anneau | 20 + 20 | 19 + 19 |
| PCBWay, anneau + trou à trou | 95 + 31 | 95 + 31 |
| JLCPCB / PCBWay | 40 / 126 | 38 / 126 |

**Fabrication bloquée.** Le déficit de perçage près de U601 observé en H318 persiste.
