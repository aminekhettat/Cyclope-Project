# H325 · Horloge de la caméra avant translation

[Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Fichiers et règles vérifiés](Empreintes.csv).

La copie repart de H324. Le via MCLK_ESP passe de 0,40 à 0,45 mm à perçage constant de 0,20 mm. Son centre se décale de 21 µm vers la droite et de 31 µm vers le bas. Les axes des pistes d’horloge ne changent pas. Le déplacement des coudes de EN_CORE sur In2 et de ESP_EN sur F.Cu libère le passage. Le [premier essai](essai1/ecarts.txt) a révélé une distance de 0,1295 mm à ESP_EN. Le [second essai](essai2/ecarts.txt) avance le départ de la diagonale de 34 µm et provoque trois écarts. Le [troisième](essai3/ecarts.txt) limite la modification au voisinage de MCLK_ESP et atteint 0,1471 mm. Le quatrième introduit un décalage horizontal de 22,773 µm entre deux segments à 45°. Cette longueur d’axe est inférieure à la largeur de piste. Le cuivre est continu et sa forme finale doit être inspectée dans le tracé de fabrication.

La validation de l’horloge devra inclure la nouvelle capacité parasite du via et le couplage vers les commandes voisines. Un résultat géométrique conforme ne qualifie pas les fronts à 24 MHz.

| Contrôle | H324 | H325 |
|---|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 |
| JLCPCB, diamètre + anneau | 12 + 12 | 11 + 11 |
| PCBWay, anneau + trou à trou | 95 + 35 | 95 + 35 |

**Fabrication bloquée.** Les onze vias restants représentent vingt-deux écarts au profil JLCPCB.
