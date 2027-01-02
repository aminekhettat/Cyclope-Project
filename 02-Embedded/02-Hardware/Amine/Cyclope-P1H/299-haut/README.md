# H299 · Les 96 écarts projet sont corrigés

**Fabrication bloquée.** Première copie avec ERC et DRC projet à zéro, sans ouverture ni divergence schéma-carte. Les deux profils fabricants restent en échec. Conserver cette révision comme témoin.

[Projet](Correction/Cyclope.kicad_pro) · [Carte](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [ERC](test-reports/ERC.json) · [DRC projet](test-reports/Projet.json) · [JLCPCB](test-reports/JLCPCB.json) · [PCBWay](test-reports/PCBWay.json) · [Empreintes SHA-256](Empreintes.csv)

## Progression

| Contrôle KiCad | H227 | H294 | H296 | H297 | H298 | H299 |
|---|---:|---:|---:|---:|---:|---:|
| Largeur projet | 29 | 0 | 0 | 0 | 0 | 0 |
| Isolements projet | 45 | 32 | 22 | 0 | 0 | 0 |
| Distances au bord | 22 | 17 | 17 | 17 | 12 | 0 |
| Total projet | 96 | 49 | 39 | 17 | 12 | 0 |
| ERC | 0 | 0 | 0 | 0 | 0 | 0 |
| JLCPCB | 966 | 180 | 175 | 169 | 167 | 171 |
| PCBWay | 732 | 318 | 309 | 297 | 290 | 292 |

Chaque profil est appliqué séparément. Les premiers totaux peuvent sous-estimer les familles saturées à 199. Le projet est identique octet par octet à H227 et sa liste d’exclusions DRC est vide. Le remplissage précède les contrôles avec erreurs et avertissements. Le contrôle automatisé refuse encore la libération.

## Modification physique

Deux traversées permettent à CHGLED de contourner J2 et les boutons en passant du verso à In2 puis au verso. VRTC et les signaux voisins sont décalés. La masse de SW2 rejoint désormais un via plus éloigné, à contrôler pour les retours ESD. Les deux vias ajoutés compensent ceux retirés en H296 et H298. Les essais intermédiaires sont rejetés.

La [comparaison avec H227](Comparaison.txt) confirme 166 références, mêmes affectations de pastilles, même contour, quatre couches, épaisseur de 1 mm et mêmes positions pour le WROOM, J1 à J3 et les trois boutons. Aucun segment sur In1. La masse de cette couche reste en une composante et passe de 859,385 à 841,354 mm². V33 sur In2 reste en deux composantes et passe de 393,575 à 367,587 mm². La continuité géométrique ne prouve pas l’impédance des retours.

Les [longueurs](Longueurs.csv) somment les segments de chaque net, branches comprises, hors vias et plans. USB_DM et USB_DP restent à 39,982 et 39,751 mm. BAT gagne 0,083 mm et DOVDD 1,281 mm. Requalifier le courant et les retours après correction des profils. Le choix de C110 de H292 reste candidat.

## Écarts non résolus

* JLCPCB signale 78 diamètres et 78 anneaux concernant les mêmes 78 vias de 0,40 mm, plus 15 défauts d’isolement.
* PCBWay signale 172 anneaux sur les vias de 0,40 et 0,45 mm, 69 jeux trou-trou, 36 jeux au trou et 15 isolements. Les 146 autres vias mesurent 0,50 mm. Tous les perçages de vias sont de 0,20 mm.

Reconstruction dans un répertoire jetable sans manifeste préexistant avec `bash essai.sh` puis `bash final.sh` et `python3 lecture.py comparaison python3 comparaison.py`. Sur les preuves existantes, `python3 lecture.py verification python3 verification.py` doit refuser la fabrication. Les tests de défauts du lecteur ne remplacent pas une exécution de pipeline. Les outils KiCad et les rapports sont locaux, sans dépendance TCP.
