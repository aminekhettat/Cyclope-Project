# H201 · Renfort partiel de l’alimentation du cœur

**Copie d’étude uniquement.** Le [projet KiCad](Partiel/Cyclope.kicad_pro) repart de [H179](../179-diagonale/README.md). [H198](../198-coeur/README.md) reste le témoin à six renforts. On cherche ici à réduire la chute en fonctionnement sans reproduire les deux franchissements supplémentaires de 1,575 V lors d’un défaut interne de U153.

## Géométrie et contrôles

Le [seul renfort](Segments.csv) passe de 130 à 280 µm sur In2, entre X = 83,7 et 88,3 mm à Y = 68 mm. Les [surfaces](Surfaces.csv) donnent 0,7164 mm² de cuivre supplémentaire, soit environ 0,116 mg à 18 µm. Les 166 implantations et les 318 vias restent à leur place. Le [contrôle](comparer.py) vérifie les géométries de puissance après remplissage.

[ERC](erc.json), parité et connexions restantes à zéro. Le [DRC de référence](reference.json) conserve 45 écarts de jeu, 39 de largeur et 22 de retrait du bord. Les profils [expérimental](experimental.json), [0,1016](1016.json), [0,11](110.json) et [0,11 avec retrait 0,30](030.json) donnent zéro. Ces profils ne remplacent pas la référence.

## Distribution

Au [pas de 40 µm](DVDD-0.04.csv), l’aller de U153.5 à J2.15 passe de 157,066 à 138,291 mΩ à 20 °C. L’intégralité du gain vient de la couche interne. À 70 °C et 80 mA le gain attendu sur cet aller vaut 1,80 mV. La mesure différentielle sur module doit aussi inclure la nappe et le retour commun. La comparaison des matrices et les contrôles en défaut sont nécessaires avant toute décision.

Reproduction sous jetable.py à priorité basse dans ce dossier avec `bash suite.sh`, puis `bash plans.sh`, `bash transfert.sh` et `python3 cpu.py seuils python3 seuils.py`. [AMDEC](AMDEC.csv) ouverte.
