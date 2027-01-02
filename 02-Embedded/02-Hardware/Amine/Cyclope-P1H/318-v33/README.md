# H318 · Alimentation V33 de U601

**Fabrication bloquée.** [Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Fichiers et règles contrôlés](Empreintes.csv).

| Mesure | H314 | H315 | H316 | H317 | H318 |
|---|---:|---:|---:|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 | 0 | 0 | 0 |
| JLCPCB | 48 | 46 | 44 | 42 | 40 |
| PCBWay | 128 | 126 | 126 | 126 | 126 |
| Diamètres 0,40 / 0,45 / 0,50 mm | 24 / 72 / 222 | 23 / 72 / 223 | 22 / 73 / 223 | 21 / 74 / 223 | 20 / 75 / 223 |

Le via V33 près de la patte 10 de U601 atteint 0,45 mm à trou de 0,20 mm. La branche locale USB_DM sur F.Cu est décalée de 28 µm vers la droite. Le jeu vertical entre le via et la portion horizontale de USB_DM vaut 78,950 − 78,5094 − 0,225 − 0,065 = 0,1506 mm. Les axes et perçages de USB_DP sont conservés.

Le jeu de perçage V33–USB_DM diminue de 0,4415 à 0,4275 mm et reste en défaut sous PCBWay, qui annonce 0,4995 mm minimum dans le rapport. Ne pas considérer cette reprise comme une solution pour les deux fabricants. Vérifier également l’intégrité de la paire USB et le jeu de fabrication au voisinage de U601.

Les [881 contacts](Recouvrements.txt) et les [64 passages périphériques](PassagesApres.csv) subsistent. Les [longueurs cumulées](Longueurs.csv) atteignent 39,98239 mm sur DM et 39,75066 mm sur DP. Les [plans](Plans.csv) comptent une composante de 835,26 mm² sur In1 et deux composantes V33 totalisant 361,66 mm² sur In2. Les [166 références et affectations de pastilles](Comparaison.txt) sont conservées face à H227.
