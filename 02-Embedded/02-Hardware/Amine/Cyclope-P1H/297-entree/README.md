# H297 · Entrée du passage sous J1

[Carte KiCad](Correction/Cyclope.kicad_pcb) · [rapports natifs](test-reports/) · [empreintes de contrôle](Empreintes.csv) · [liste des écarts](ecarts.txt). Fabrication interdite.

| Famille | H227 | H296 | H297 |
|---|---:|---:|---:|
| ERC, ouvertures et parité | 0 | 0 | 0 |
| Largeur projet | 29 | 0 | 0 |
| Isolement projet | 45 | 22 | 0 |
| Bord projet | 22 | 17 | 17 |
| Total projet | 96 | 39 | 17 |
| JLCPCB | 966 | 175 | 169 |
| PCBWay | 732 | 309 | 297 |

Les dégagements de bord restants concernent CHGLED au verso (11) et VRTC sur In2 (6). JLCPCB signale 77 diamètres, 77 anneaux et 15 isolements. PCBWay signale 171 anneaux, 69 jeux trou-trou, 42 jeux au trou et 15 isolements. Les totaux ne se cumulent pas.

Le [routage](optimiser.py) déplace R13 de −30 et −280 µm en X et Y, R113 de +50 et −35 µm. Il déplace les vias de BOOT et SCK et reprend les entrées sur les trois couches de signaux. Les coudes décalés répartissent les quatre voies sans emprunter In1. Ni le contour ni le module WROOM ni les connecteurs ni les pistes USB ne changent.

Les axes des deux diagonales parallèles V33 et ARM_N sont séparés de 0,433/√2 mm. Après les demi-largeurs de 0,090 et 0,065 mm, le jeu nominal vaut 0,1512 mm, seulement 1,2 µm au-delà de la règle projet. Vérifier également l’ouverture du masque près de R13 et la marge du perçage SCK. Ce résultat ne vaut pas qualification électrique ou industrielle.

Les quatre essais intermédiaires sont rejetés, notamment le premier qui ouvrait GPIO13. Les rapports finaux après remplissage correspondent à la carte conservée. Pour reproduire sous garde CPU dans un espace jetable sans manifeste, exécuter `bash essai.sh` puis `bash final.sh`.
