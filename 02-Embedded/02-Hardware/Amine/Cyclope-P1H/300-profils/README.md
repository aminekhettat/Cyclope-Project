# H300 · Vias et distribution 3,3 V

**Fabrication bloquée.** [Carte](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Empreintes](Empreintes.csv).

| Mesure | H299 | H300 |
|---|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 |
| Vias de 0,40 / 0,45 / 0,50 mm | 78 / 94 / 146 | 50 / 81 / 187 |
| JLCPCB, diamètre + anneau + isolement | 78 + 78 + 15 | 50 + 50 + 14 |
| JLCPCB, total | 171 | 114 |
| PCBWay, anneau + trou-trou + jeu au trou + isolement | 172 + 69 + 36 + 15 | 131 + 46 + 13 + 14 |
| PCBWay, total | 292 | 204 |

Le calcul déplace les axes de 0,14 mm maximum par coordonnée, composants fixes, diamètre croissant par pas de 0,05 mm et perçage maintenu à 0,20 mm. Les écarts de distance aux trous sont traités séparément des jeux entre cuivres. Voir [le calcul](optimiser.py) et [ses contraintes actives ou déficitaires](essai1/Marges.csv).

La première carte n’avait aucune violation géométrique projet mais une ouverture entre les pastilles 2 et 4 de U601. Une liaison vers la droite laissait le même îlot isolé. Le [raccord retenu](raccord.py) relie explicitement le via de V33 à la piste inférieure par une piste de 0,15 mm en In2 entre SIO_C et ARM_N. Les rapports du dernier essai sont à la racine du dossier test-reports. Les essais 1 à 4 sont rejetés.

Les 871 intersections via-piste précédentes persistent. Les [plans](Plans.csv) perdent 2,70 mm² sur In1 et 2,06 mm² sur In2. In1 conserve une composante de masse et In2 deux composantes V33. Ces comptages ne remplacent ni le contrôle des [contacts](Contacts.csv) ni la qualification des étranglements. Vérifier en priorité la chute sous charge et le retour de U601 lors de l’évaluation électrique finale.

## Reproduction et contrôle de non-régression

Dans un espace jetable sans manifeste, lancer `bash essai.sh` puis `bash final.sh` et `python3 lecture.py liaison python3 contacts.py`. Le solveur peut choisir une solution géométrique différente suivant sa version. Le script reprise.sh n’est utile que pour rejouer le raccord sur la sortie du solveur.

Les [tests locaux](Pannes.txt) couvrent 26 altérations de rapports, 16 injections de panne et 4 reprises. La lecture nominale doit constater zéro violation projet et refuser la libération de H300. Le job GitLab local inclut cette régression après H288. Aucun pipeline distant lancé. Les entrées sont des fichiers locaux, sans dépendance TCP. Les erreurs et délais de lecture sont injectés sur des copies temporaires, sans toucher au dépôt d’origine.
