# H286 · Reprise des couloirs sur la copie H227

**Carte intermédiaire, fabrication bloquée.** [Projet](Correction/Cyclope.kicad_pro) · [Cuivre](Correction/Cyclope.kicad_pcb) · [ERC](test-reports/ERC.json) · [DRC projet](test-reports/Projet.json) · [JLCPCB](test-reports/JLCPCB.json) · [PCBWay](test-reports/PCBWay.json) · [Empreintes SHA-256](Empreintes.csv).

Le [générateur](partiel.py) reprend H244 issue de H227, applique les largeurs de H285, réorganise GPIO12, GPIO13, SDA, EN_CORE et ESP_EN en In2 et déplace CHGLED côté B. Le via GND à X 78,20 mm passe de Y 63,90 à 64,00 mm. Même contour et plan In1. Aucun composant déplacé. Les zones sont remplies avant les contrôles avec le projet inchangé et chaque profil Druid 4 couches chargé séparément. Zéro ERC sur 11 feuilles, zéro circuit ouvert et zéro divergence schéma-carte pour les trois contrôles. Les performances électriques seront réévaluées après correction physique.

| Famille | Projet H227 → H286 | JLCPCB H227 → H286 | PCBWay H227 → H286 |
|---|---:|---:|---:|
| Largeurs | 29 → 0 | 0 | 0 |
| Isolements | 45 → 38 | 33 → 48 | 33 → 54 |
| Bord | 22 → 19 | 0 | 0 |
| Trou et cuivre | 0 → 0 | 0 | 49 → 46 |
| Entre trous | 0 | 0 | 84 → 85 |
| Diamètre | 0 | 199 → 199 | 0 |
| Couronne | 0 | 199 → 199 | 199 → 199 |
| Encre sur pastille | 0 | 199 → 176 | 199 → 176 |
| Hauteur de texte | 0 | 168 → 168 | 0 |
| Épaisseur | 0 | 168 → 168 | 168 → 168 |
| Total | 96 → 57 | 966 → 958 | 732 → 728 |

Les plafonds à 199 empêchent de déduire le nombre réel de sites. Les défauts de jeu entre pistes atteignent 0,075 mm pour 0,150 mm requis. La nouvelle géométrie introduit aussi un écart supplémentaire entre perçages PCBWay. Aucun feu vert sur la baisse du total.

## Obstacles physiques

Entre le via V33 à Y 80,90 mm et le bord Y 82,55 mm, le centre de la première piste doit rester à Y ≥ 81,315 mm et celui de la dernière à Y ≤ 81,985 mm. Les quatre signaux nécessitent trois intervalles de 0,280 mm. Il manque 0,170 mm en conservant les vias actuels de 0,400 mm. Avec un diamètre de 0,500 mm pour une couronne de 0,150 mm et un trou de 0,200 mm, il manque 0,220 mm. Une voie doit changer de chemin ou les obstacles doivent se déplacer. Les ouvertures de 0,400 mm entre pastilles D6 et C110 sont également inférieures aux 0,430 mm requis.

Les [passages](Acces.txt) sur une seule couche ont été évalués avec pistes et emprises fixes dans une fenêtre locale. Le [premier essai](Initial.txt) crée 29 courts-circuits et le [déplacement groupé](Translation.txt) en crée six. Les deux sont rejetés. Le [troisième essai](Partiel.txt) conserve neuf interactions trou-cuivre, supprimées dans [la copie actuelle](ecarts.txt).

## Contrôles locaux

Exécuter `python3 lecture.py verification python3 verification.py` dans le dossier sous jetable.py. La matrice bornée vérifie 26 défauts artificiels et le rétablissement après chacun. Le contrôle final retourne un échec si un seul écart demeure. L’inventaire par famille est disponible avec `--inventaire`. Le contrôle des empreintes détecte un changement après établissement du manifeste. Aucun pipeline distant déclenché. Pour reconstruire dans un nouveau dossier de travail, utiliser `bash suite.sh partiel.py` puis `python3 lecture.py inventaire python3 verification.py --inscrire --inventaire` sans réutiliser un ancien manifeste. Les identifiants générés par KiCad peuvent changer.
