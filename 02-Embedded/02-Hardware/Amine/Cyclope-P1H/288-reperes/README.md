# H288 · Correction de la sérigraphie sur H286

**Fabrication bloquée.** [Projet](Correction/Cyclope.kicad_pro) · [Carte](Correction/Cyclope.kicad_pcb) · [ERC](test-reports/ERC.json) · [DRC projet](test-reports/Projet.json) · [JLCPCB](test-reports/JLCPCB.json) · [PCBWay](test-reports/PCBWay.json) · [Empreintes SHA-256](Empreintes.csv).

KiCad 9.0.8 retrouve zéro erreur ERC sur 11 feuilles, zéro liaison ouverte et zéro divergence schéma-carte sur les trois profils. La [preuve géométrique](preuve.py) compare les pistes, les 318 vias et les 166 implantations à H286. La différence symétrique des [deux plans remplis](Zones.csv) vaut 0 mm². Le schéma conserve son contenu électrique. Les [34 affectations locales](Affectations.csv) étendent les contours H244 à 11 condensateurs et 23 points de test.

| Famille | Projet H227 → H288 | JLCPCB H227 → H288 | PCBWay H227 → H288 |
|---|---:|---:|---:|
| Largeurs | 29 → 0 | 0 | 0 |
| Isolements | 45 → 38 | 33 → 48 | 33 → 54 |
| Bord | 22 → 19 | 0 | 0 |
| Trou et cuivre | 0 | 0 | 49 → 46 |
| Entre trous | 0 | 0 | 84 → 85 |
| Diamètre | 0 | 199 → 199 | 0 |
| Couronne | 0 | 199 → 199 | 199 → 199 |
| Encre sur pastille | 0 | 199 → 0 | 199 → 0 |
| Hauteur | 0 | 168 → 0 | 0 |
| Épaisseur | 0 | 168 → 0 | 168 → 0 |
| Total | 96 → 57 | 966 → 446 | 732 → 384 |

Les compteurs à 199 sont plafonnés. Le contrôle indépendant retrouve [zéro couple encre–pastille](Restes.csv) sur les deux faces avec les 336 dessins et 168 textes. Les références et les deux mentions en face arrière mesurent 1 mm de haut avec un trait de 0,15 mm. Aucun nom de signal ajouté. Malgré la conformité d’impression, les [positions](Positions.csv) nécessitent encore un travail de lisibilité. 75 rectangles de texte recoupent les projections de corps estimées, contre 88 au [premier essai](Premiere.csv). R28 est à 20,33 mm de son origine. Mesurer la visibilité après assemblage. Les 57 écarts de cuivre de H286 subsistent, dont des jeux de 0,075 mm.

## Reproduction et contrôle des preuves

Sur une copie de travail neuve sous jetable.py, exécuter `bash suite.sh` puis `python3 lecture.py cuivre python3 preuve.py`. Le manifeste déjà enregistré interdit un écrasement involontaire. La commande `python3 lecture.py controle python3 verification.py` doit signaler un échec tant que les DRC ne sont pas nuls. Les profils Druid 1.2.0 de la machine sont appliqués séparément, sans changement des contraintes du projet.

La [suite locale](pannes.py) couvre les 26 scénarios sur données générées de H286, puis 16 pannes de lecture sur copies jetables. Elle simule absence, écriture partielle, délai dépassé et erreur d’entrée-sortie pour chacun des quatre rapports. Les profils fictifs sont limités à cette épreuve de lecture. Les contrôles KiCad ci-dessus emploient les profils réels. [Résultats](Pannes.txt) avec quatre reprises après restauration. Le job GitLab bloquant ne contrôle que l’intégrité de cette suite sur H288. Aucune exécution distante ni qualification de production. Les garde-fous de diffusion demeurent indépendants.
