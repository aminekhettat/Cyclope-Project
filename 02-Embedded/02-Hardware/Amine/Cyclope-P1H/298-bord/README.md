# H298 · Dégagement du bord près de U1

[Carte](Correction/Cyclope.kicad_pcb) · [rapports natifs](test-reports/) · [empreintes](Empreintes.csv) · [écarts projet](ecarts.txt). Fabrication bloquée.

| Profil | H297 | H298 | Écarts |
|---|---:|---:|---|
| Projet | 17 | 12 | 9 bords CHGLED et 3 bords VRTC |
| JLCPCB | 169 | 167 | 76 diamètres, 76 anneaux et 15 isolements |
| PCBWay | 297 | 290 | 170 anneaux, 69 jeux trou-trou, 36 jeux au trou et 15 isolements |

ERC, ouvertures et parité à zéro. La partie droite de VRTC passe en In2 à 0,500 mm du bord, soit exactement le minimum du projet. DOVDD rejoint la face avant à X 114,758 et Y 63,985 mm. Son détour au verso est supprimé, soit un via de moins et 316 au total. Le tronçon final de 0,13 mm commence plus tôt. Le courant de pointe, les chutes et le couplage vers TS demandent une nouvelle vérification avant toute validation. Le via de masse près de U4 a changé de position. Contrôler aussi les retours du module.

Les largeurs de BAT de 0,28 à 0,56 mm dans la zone sont conservées. Les coudes, les accès à U1, les vias et les longueurs changent. C26 et TP19 sont déplacés de quelques dixièmes de millimètre au plus. Les boutons et la mécanique restent fixes. Les huit essais précédents sont rejetés, leurs scripts et rapports servent au diagnostic. Pour reproduire la version retenue en dossier jetable sans manifeste, lancer `bash essai.sh` puis `bash final.sh`.
