# H226 · Deux pistes élargies sur In2

**Écarter cette copie.** L’[essai KiCad](Liaisons/Cyclope.kicad_pro) passe de 97 à 95 écarts de référence. Deux distances [EN_CORE vers GPIO13](Isolements.csv) passent pourtant de 135 à 125 µm. Elles étaient déjà sous les 150 µm de référence. La règle expérimentale à 110 µm ne suffit donc pas pour départager ces variantes.

Par rapport à H223, seules les largeurs de deux tronçons passent de 110 à 130 µm, EN_CORE sur 2,25 mm et SDA sur 0,119 mm. Les axes, 166 implantations, 318 vias et le schéma restent identiques. [Référence](reference.json) avec 28 largeurs, 45 isolements et 22 retraits. Aucun écart ERC, de parité ou de connexion. Zéro aux quatre profils complémentaires expérimental, 0,1016, 0,11 et 0,11 avec bord à 0,30 mm.

Le [plan V33](Surfaces.csv) perd environ 0,0214 mm². Sur les [72 coefficients](Plan.csv) à deux maillages, l’écart maximal est de 0,00902 µΩ face à H164 dont H223 reprend les plans. La comparaison ne permet pas de conclure à un gain électrique.

Sous jetable.py à priorité basse, utiliser `bash suite.sh`, `python3 cpu.py verifier python3 verifier.py`, `bash plans.sh` puis `python3 cpu.py comparaison python3 comparer.py`. [Journal CPU](ChargeCPU.csv) et [AMDEC](AMDEC.csv).
