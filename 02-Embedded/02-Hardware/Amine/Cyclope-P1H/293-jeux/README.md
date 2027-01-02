# H293 · Jeux aux bords de la carte

La [copie KiCad](Correction/Cyclope.kicad_pcb) part de H292. Les composants et leurs empreintes restent fixes. Le calcul déplace les extrémités de segments et les centres de vias dans deux bandes périphériques, de 0,22 mm maximum par axe. Il conserve les directions, les largeurs et le perçage. Les plans sont remplis avant contrôle.

| Contrôle | H292 | H293 | Écarts encore signalés |
|---|---:|---:|---|
| ERC | 0 | 0 | aucun |
| Projet | 50 | 50 | 33 isolements et 17 distances au bord |
| JLCPCB | 253 | 248 | 105 diamètres, 105 anneaux, 38 isolements |
| PCBWay | 339 | 329 | 199 anneaux affichés, 64 distances entre trous, 44 isolements, 22 distances au trou |

Aucune ouverture ni divergence schéma-carte dans les trois rapports. Le compteur des anneaux PCBWay sature à 199 pour 207 vias de diamètre inférieur à 0,50 mm avec 0,20 mm de perçage. Les totaux des profils sont indépendants. La fabrication reste bloquée.

Le premier essai conservé dans essai1 donnait 67 écarts et une ouverture sur V33 à U601. Le calcul prenait la couche de la pastille au lieu de celle de l’empreinte CMS. Le second tient compte du verso et immobilise les nœuds centraux. Le minimum de la fonction de coût ne prouve ni la conformité des distances ni l’intégrité des retours.

Pour reproduire dans une copie jetable, lancer `bash essai.sh` puis `bash final.sh` sans manifeste préexistant. Les [rapports natifs](test-reports/), [empreintes](Empreintes.csv) et [écarts](ecarts.txt) font foi. Marges.csv décrit les contraintes du calcul, avec une réserve numérique de 1 µm.
