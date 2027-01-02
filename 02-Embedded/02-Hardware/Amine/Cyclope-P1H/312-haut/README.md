# H312 · Via DOVDD au voisinage de SW1

**Fabrication bloquée.** [Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Fichiers et règles contrôlés](Empreintes.csv).

La copie élargit le via DOVDD de 0,40 à 0,45 mm, perçage 0,20 mm. Son centre passe de (114,758 · 63,984038) à (114,817 · 64,008) mm. Les axes de BAT et TS sont décalés vers le bas localement, avec retour par deux segments à pente 1/3, soit 18,4°. Les largeurs de 0,50 et 0,13 mm sont conservées.

Le [premier essai](essai1/ecarts.txt) déplaçait simultanément les vias SDA, VBUS et GND et créait huit défauts. La [deuxième passe](essai2/ecarts.txt) conservait des coudes à 45° trop rapprochés. La [troisième](essai3/ecarts.txt) déplaçait TP19 dans la zone occupée par C2. La solution retient le TP19 initial. Vérifier la marge réelle autour du via DOVDD et le couplage vers la sonde TS sur le tracé définitif.

| Contrôle | H311 | H312 |
|---|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 |
| Vias Ø 0,40 / 0,45 / 0,50 mm | 27 / 72 / 219 | 26 / 73 / 219 |
| JLCPCB, diamètre + anneau | 27 + 27 | 26 + 26 |
| PCBWay, anneau + trou à trou | 99 + 33 | 99 + 33 |
| JLCPCB / PCBWay | 54 / 132 | 52 / 132 |

Les [879 contacts géométriques](Recouvrements.txt) et les [64 passages périphériques](PassagesApres.csv) subsistent. Les [plans](Plans.csv) conservent une composante GND sur In1 de 835,63 mm² et deux composantes V33 sur In2 totalisant 361,89 mm². Les [166 références et affectations de pastilles](Comparaison.txt) sont conservées face à H227.
