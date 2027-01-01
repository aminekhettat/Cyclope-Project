# H225 · Quatre élargissements sur In2

**Écarter cette copie.** Le total du [DRC de référence](reference.json) passe de 97 à 94 écarts. La réduction masque un nouvel écart de jeu entre GPIO12 et GPIO13. Le [comparatif individuel](Isolements.csv) donne 0,140 mm sur cette paire au lieu des 0,150 mm exigés. Deux jeux EN_CORE vers GPIO13 diminuent de 0,135 à 0,115 et 0,125 mm respectivement.

Le [projet témoin](Commandes/Cyclope.kicad_pro) part de H223 et applique les quatre élargissements de 110 à 130 µm présélectionnés en [H224](../224-retrait/README.md). Il conserve les axes, les 166 implantations, les 318 vias et le schéma. Les 94 écarts se décomposent en 26 largeurs, 46 isolements et 22 retraits. [ERC](erc.json), parité, connexions restantes, [expérimental](experimental.json), [0,1016](1016.json), [0,11](110.json) et [0,11 avec bord 0,30](030.json) restent à zéro.

Le [plan V33](Surfaces.csv) perd environ 0,0214 mm². Sur les six ports d’injection et de mesure, les [72 coefficients comparés](Plan.csv) diffèrent de moins de 0,010 µΩ entre H223 et H225 aux deux maillages. La comparaison emploie les matrices H164 car H223 conserve exactement ces plans et leur connectique. Ne pas interpréter ce faible écart comme une amélioration électrique. Les jeux locaux suffisent à rejeter la variante.

Sous jetable.py à priorité basse, utiliser `bash suite.sh`, `python3 cpu.py verifier python3 verifier.py`, `bash plans.sh` puis `python3 cpu.py comparaison python3 comparer.py`. [Journal CPU](ChargeCPU.csv) et [AMDEC](AMDEC.csv).
