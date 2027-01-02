# H294 · Diamètres et isolements

[Carte](Correction/Cyclope.kicad_pcb) issue de H293, [contrôles KiCad](test-reports/), [empreintes](Empreintes.csv). Fabrication bloquée. Les zones sont remplies. ERC, liaisons ouvertes et divergences de parité à zéro.

| Famille | H227 | H293 | H294 |
|---|---:|---:|---:|
| Projet, largeur | 29 | 0 | 0 |
| Projet, isolement | 45 | 33 | 32 |
| Projet, bord | 22 | 17 | 17 |
| Projet, total | 96 | 50 | 49 |
| JLCPCB, total | 966 | 248 | 180 |
| PCBWay, total | 732 | 329 | 318 |

Le [calcul mixte](optimiser.py) déplace les axes de 80 µm maximum par coordonnée. Il autorise uniquement des augmentations de diamètre par pas de 50 µm, sans modifier les trous de 0,20 mm. Les séparateurs du modèle ne représentent pas toutes les règles de perçage. Les rapports priment.

* Sur 318 vias, les diamètres de 0,40 / 0,45 / 0,50 mm passent de 105 / 102 / 111 à 78 / 94 / 146. JLCPCB signale encore 78 diamètres, 78 anneaux et 24 isolements.
* PCBWay affiche 172 anneaux en écart contre 199 affichés sur 207 calculés auparavant. Les isolements passent de 44 à 33. Deux régressions restent à reprendre, 69 jeux trou-trou contre 64 et 44 jeux au trou contre 22.
* Les [862 contacts](Contacts.csv) antérieurs entre pistes et vias subsistent. Le plus faible recouvrement géométrique parmi les 863 intersections vaut 0,68 µm. Une intersection tangentielle ne démontre pas la qualité du raccordement.
* Les [surfaces](Plans.csv) diminuent de 2,93 mm² sur In1 GND et 1,20 mm² sur In2 V33. GND garde une composante et V33 deux. Ces résultats ne qualifient ni les retours ni l’échauffement.

Reproduction dans un dossier jetable sans manifeste existant, avec les mêmes dépendances que H293. Exécuter successivement `bash essai.sh`, `bash final.sh` et `python3 lecture.py liaison python3 contacts.py`. Les charges enregistrées distinguent les admissions et suspensions.
