# H315 · Retour de masse des protections D1 et D3

**Fabrication bloquée.** [Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Fichiers et règles contrôlés](Empreintes.csv).

| Mesure | H314 | H315 |
|---|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 |
| Vias Ø 0,40 / 0,45 / 0,50 mm | 24 / 72 / 222 | 23 / 72 / 223 |
| JLCPCB, diamètre + anneau | 24 + 24 | 23 + 23 |
| PCBWay, anneau + trou à trou | 96 + 32 | 95 + 31 |
| JLCPCB / PCBWay | 48 / 128 | 46 / 126 |

Le via GND commun passe de 0,40 à 0,50 mm à trou constant. Son axe rejoint directement la jonction des pistes de masse sur B.Cu. D1 remonte de 0,18 mm sur le tronçon vertical de USB_DP. Les axes et largeurs des deux lignes USB restent inchangés. Le jeu horizontal entre C5 et le via vaut 115,432 − 115,025 − 0,250 = 0,157 mm. Vérifier la dispersion de fabrication, les inductances des retours ESD, le point de raccordement réel sur D1 et la continuité d’impédance avant décision.

Le [premier essai](essai1/ecarts.txt) approchait C5 à 0,115 mm. Les [deuxième](essai2/test-reports/JLCPCB.json) et [troisième](essai3/test-reports/JLCPCB.json) révélaient des écarts de 0,1406 et 0,1303 mm entre le repère R109 et D1. Le déplacement final du repère de 0,18 mm conserve sa hauteur, son épaisseur et sa visibilité dans KiCad. Vérifier la lisibilité et l’identification après assemblage, notamment pour R109 situé à distance de son repère.

Les [880 contacts initiaux](Recouvrements.txt) subsistent sur 881 recensés. Les [65 passages périphériques](PassagesApres.csv) passent le contrôle géométrique. Les [plans](Plans.csv) conservent une composante GND sur In1 de 835,41 mm² et deux composantes V33 sur In2 totalisant 361,69 mm². Les [166 références et affectations de pastilles](Comparaison.txt) sont conservées face à H227.
