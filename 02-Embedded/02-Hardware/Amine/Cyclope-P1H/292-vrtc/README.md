# H292 · Passage de VRTC avec un condensateur Murata candidat

**50 écarts projet. Fabrication bloquée.** [Projet](Correction/Cyclope.kicad_pro) · [Carte](Correction/Cyclope.kicad_pcb) · [Nomenclature](BOM.csv) · [ERC](test-reports/ERC.json) · [DRC projet](test-reports/Projet.json) · [JLCPCB](test-reports/JLCPCB.json) · [PCBWay](test-reports/PCBWay.json) · [Empreintes SHA-256](Empreintes.csv).

## Choix soumis à qualification

[H290](../290-c110/README.md) a écarté le dessin proposé pour le Samsung. Les [emplacements de perçage](Passage.txt) disponibles autour de VRTC sont limités par SDA, EN_SENSE et les emprises de C27 et U109. H292 repart de [H291](../291-d6/README.md) et teste pour C110 uniquement le [Murata GRM155R71C104KA88D, JLCPCB C71629](https://jlcpcb.com/partdetail/MurataElectronics-GRM155R71C104KA88D/C71629), 100 nF, 16 V, ±10 %, X7R, 0402. Le catalogue le classe Extended. Le stock, les frais et la capacité effective sous tension restent à confirmer.

Le [guide Murata de refusion, p.176](https://datasheet.octopart.com/GRM155R71C104KA88D-Murata-datasheet-120101189.pdf#page=176) donne pour la taille 1 × 0,5 mm dans la classe ±0,10 mm des plages de 0,30 à 0,50 mm pour l’intervalle, 0,35 à 0,45 mm pour la longueur de plage et 0,40 à 0,60 mm pour sa largeur. Le [dessin local](Correction/Cyclope.pretty/C_0402_1005Metric_GRM155_H292.kicad_mod) retient respectivement 0,48, 0,44 et 0,56 mm. L’axe de 0,13 mm laisse (0,48 − 0,13) / 2 = 0,175 mm nominal, soit 25 µm de réserve de chaque côté. Faire qualifier le masque, la pâte, la tenue en flexion et l’assemblage. Ne pas substituer le Samsung automatiquement sur cette empreinte.

Le [recoupement](Nomenclature.txt) identifie 166 références de carte et zéro différence de valeur, code, MPN ou empreinte dans les dix feuilles. Le drapeau électrique #FLG01 reste hors nomenclature. Le total de 136 pièces codées pour 52 codes inclut R33 non montée. À périmètre monté, 135 composants pour 51 codes contre 135 pour 50 en H291. Les 30 autres références sont des points de test. L’ajout d’un code est provisoire.

## Contrôles sur la même carte

| Famille | Projet H227 → H292 | JLCPCB H227 → H292 | PCBWay H227 → H292 |
|---|---:|---:|---:|
| Largeurs | 29 → 0 | 0 | 0 |
| Isolements | 45 → 33 | 33 → 43 | 33 → 49 |
| Bord | 22 → 17 | 0 | 0 |
| Trou et cuivre | 0 | 0 | 49 → 25 |
| Entre trous | 0 | 0 | 84 → 66 |
| Diamètre | 0 | 199 → 105 | 0 |
| Couronne | 0 | 199 → 105 | 199 → 199 |
| Encre sur pastille | 0 | 199 → 0 | 199 → 0 |
| Hauteur et épaisseur | 0 | 336 → 0 | 168 → 0 |
| Total | 96 → 50 | 966 → 253 | 732 → 339 |

Les compteurs de 199 sont plafonnés. Le relevé physique H289 reste applicable aux vias inchangés. Les trois contrôles KiCad donnent zéro liaison ouverte et zéro divergence schéma-carte. ERC sans défaut. Les défauts sous J1, les retours de décharge de D6 et les réserves de cuivre restent ouverts. Aucune exclusion ni dérogation.

Sur une copie de travail neuve sous jetable.py, utiliser `bash suite.sh` puis `python3 lecture.py recoupement python3 nomenclature.py`. Le [journal](Resultat.txt) expose les écarts et le refus de fabrication.
