# H313 · Reprise des axes et contrôle des jonctions

**Fabrication bloquée.** [Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Fichiers et règles contrôlés](Empreintes.csv).

| Mesure | H312 | H313 |
|---|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 |
| Vias Ø 0,40 / 0,45 / 0,50 mm | 26 / 73 / 219 | 24 / 72 / 222 |
| JLCPCB, diamètre + anneau | 26 + 26 | 24 + 24 |
| PCBWay, anneau + trou à trou | 99 + 33 | 96 + 32 |
| JLCPCB / PCBWay | 52 / 132 | 48 / 128 |

La recherche conserve les axes de BAT, TS, DOVDD, IRQ et de la paire USB. [Huit tronçons](Angles.csv) ont changé d’orientation. Le solveur a atteint la limite de 130 s avec une solution admissible pour le modèle, sans preuve d’optimalité. Les [deux collisions d’empreintes](essai1/ecarts.txt) de cette solution ont nécessité la reprise de C112 et R112 par reprendre.py sur la carte archivée. Pour reproduire la reprise, utiliser reprise.sh puis final.sh et analyse.sh sur une copie de travail sans les rapports produits.

Les [879 contacts initiaux](Recouvrements.txt) subsistent sur 880 au total. Les [64 passages périphériques](PassagesApres.csv) passent le contrôle géométrique. GND In1 reste en une partie pour 835,41 mm². V33 In2 reste en deux parties pour 361,82 mm².

Le contrôle complémentaire des [jonctions](Coudes.csv) identifie un angle de 85,931° sur VSYS contre 90° avant. Une dérivation ARM38 conserve un angle proche de 45°. Reprendre ces deux jonctions avant sélection.
