# H227 · Élargissement isolé de SDA

Sur la [copie KiCad](Liaisons/Cyclope.kicad_pro), le seul tronçon modifié va de (103,650 mm, 81,300 mm) à (103,769 mm, 81,300 mm) sur In2. La largeur passe de 110 à 130 µm. Le [filtre H224](../224-retrait/Largeurs.csv) prévoit 255 µm de jeu vers EN_CORE pour ce tronçon, mais seulement 100 µm si on élargit aussi la diagonale suivante. Conserver cette diagonale à 110 µm de largeur.

Le [contrôle](verifier.py) compare le schéma, les axes, 166 implantations et 318 vias à H223. Quatre couches sur 1 mm. Le remplissage modifie la [surface du plan V33](Surfaces.csv) de moins de 0,000001 mm². Ce résidu géométrique est inférieur à la résolution de l’extraction électrique.

Sous jetable.py à priorité basse, utiliser `bash suite.sh`, `python3 cpu.py verifier python3 verifier.py`, `bash plans.sh` puis `python3 cpu.py comparaison python3 comparer.py`. [Journal CPU](ChargeCPU.csv) et [AMDEC](AMDEC.csv).

**Retenir H227 comme copie de travail.** Le [DRC de référence](reference.json) donne 96 écarts dont 29 largeurs, 45 isolements et 22 retraits. Aucun changement de distance parmi les [paires signalées](Isolements.csv), aucun nouvel écart. Zéro connexion restante, divergence de parité ou erreur [ERC](erc.json). Zéro écart aux profils [expérimental](experimental.json), [0,1016](1016.json), [0,11](110.json) et [0,11 avec bord 0,30](030.json). Les [72 coefficients V33](Plan.csv) sont inchangés à la précision des fichiers aux deux maillages. Les [27 trajets H223](../223-led/Trajets.csv) restent applicables. Aucun bénéfice de consommation revendiqué.
