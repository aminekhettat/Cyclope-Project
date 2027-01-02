# H296 · Passage en In2 sous J1

[Carte](Correction/Cyclope.kicad_pcb) issue de H294 après rejet de H295. [Rapports natifs](test-reports/), [manifestes](Empreintes.csv) et [écarts projet](ecarts.txt). Fabrication bloquée.

| Contrôle | H294 | H296 | Détail H296 |
|---|---:|---:|---|
| ERC, ouvertures et parité | 0 | 0 | zéro dans chaque contrôle |
| Projet | 49 | 39 | 22 isolements et 17 bords |
| JLCPCB | 180 | 175 | 77 diamètres, 77 anneaux et 21 isolements |
| PCBWay | 318 | 309 | 171 anneaux, 69 jeux trou-trou, 45 jeux au trou et 24 isolements |

La rotation de R11 à 180° permet un raccordement V33 sur la face avant et raccourcit PG_MR. Un via V33 en moins, soit 317 vias. La reprise de RUN, ARM_N, CLR2_N et des accès V33 dégage les quatre pistes sur In2. Entre X 106,44 et 115,56 mm, les axes SDA, EN_CORE, GPIO13 et GPIO12 sont à Y 81,136, 81,418, 81,700 et 81,984 mm. Les jeux nominaux de cuivre de 0,152 à 0,154 mm laissent seulement 2 à 4 µm au-delà de la règle projet.

C11 est décalé de 143 µm vers le haut et C112 de 44 µm vers la gauche et 32 µm vers le haut. Les tracés USB et les interfaces mécaniques restent fixes. Le passage de RUN à proximité des deux condensateurs est à vérifier avec les tolérances de montage. Le profil PCBWay signale un jeu au trou supplémentaire. Ni la marge de puissance ni le couplage des pistes parallèles ne sont qualifiés.

Les dossiers essai1 à essai4 conservent les essais intermédiaires. Le dernier ajustement aligne CLR2_N. Dans une copie jetable sans manifeste, lancer `bash essai.sh` puis `bash final.sh` pour reconstruire et contrôler. Aucun des profils ne doit être ignoré.
