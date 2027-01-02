# H285 · Correction physique des largeurs sur H227

[Carte KiCad](Correction/Cyclope.kicad_pro) intermédiaire, fabrication bloquée. La copie reprend [H244](../244-contours/README.md), issue de H227 avec correction des dessins de sérigraphie. Le cuivre est initialement identique. Les 29 segments à 0,11 mm passent à 0,13 mm sur les mêmes axes. Remplissage des zones puis contrôles sur le même fichier avec KiCad 9.0.8. Aucune exclusion ajoutée. Les profils Druid quatre couches sont appliqués séparément sur copie temporaire.

| Famille | Projet H227 → H285 | JLCPCB H227 → H285 | PCBWay H227 → H285 |
|---|---:|---:|---:|
| Largeur | 29 → 0 | 0 | 0 |
| Isolement | 45 → 62 | 33 → 40 | 33 → 61 |
| Bord | 22 → 22 | 0 | 0 |
| Trou et cuivre | 0 → 7 | 0 | 49 → 53 |
| Entre trous | 0 | 0 | 84 → 84 |
| Couronne | 0 | 199 → 199 | 199 → 199 |
| Diamètre | 0 | 199 → 199 | 0 |
| Sérigraphie sur pastille | 0 | 199 → 176 | 199 → 176 |
| Hauteur | 0 | 168 → 168 | 0 |
| Épaisseur des textes | 0 | 168 → 168 | 168 → 168 |
| Total | 96 → 91 | 966 → 950 | 732 → 741 |

Les compteurs à 199 sont plafonnés. Voir [H243](../243-plafonds/README.md). Ne pas additionner les profils. [ERC](test-reports/ERC.json), connexions ouvertes et écarts de parité à zéro dans les [rapports](test-reports). Le gain en largeur s’accompagne de pertes de jeu dont sept au voisinage des perçages. Reprendre les couloirs et les deux bords avant de retenir une copie.

Depuis ce dossier sous jetable.py, exécuter `bash suite.sh base.py`. Les fichiers texte d’inventaire proviennent des rapports H227 via `python3 cpu.py inventaire python3 inventaire.py`. [Surveillance](ChargeCPU.csv).
