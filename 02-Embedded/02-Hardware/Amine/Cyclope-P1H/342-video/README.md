# H342 · Trajets vidéo, XCLK et SCCB de H333

Les [onze voies](../338-ensemble/BOM.csv) traversent U95, U96 ou U97. Le graphe suit les axes du cuivre depuis J2 vers les entrées A et depuis les sorties B correspondantes vers U4. Les deux longueurs sont additionnées pour chiffrer uniquement le temps de vol sur carte. La nappe, les délais de boîtier et les circuits actifs sont exclus de ce calcul géométrique.

La plage de 5 à 7 ps/mm est une sensibilité autour des 6 ps/mm de H260. La pénalité applique des vitesses opposées sur horloge et donnée. Enlever cette pénalité au [budget H95](../95-video/README.md) est un essai de contrainte supplémentaire. Certains délais du témoin peuvent déjà intégrer du cuivre. Les six franchissements invalides restent éliminatoires. La dispersion interboîtiers de 11,5 ns et le réseau de sortie à 47 Ω du témoin ne sont pas des garanties sur le montage RUT réel. Les fenêtres sont à mesurer au WROOM sur la nappe retenue avec les temps de préparation et de maintien de l’acquisition.

Les lignes SCCB sur GPIO14 et GPIO21 utilisent 1,5 kΩ sur DOVDD. Le front de 30 à 70 % suit ln(7/3) RC, sans rappel interne. Les bornes de 300 et 1 000 ns servent de repères de conception. Calculer la charge totale avec connecteur, nappe, sondes et capteur. Le calcul du courant à zéro utilise 2,884 V. Vérifier séparément le niveau bas, les retours hors alimentation et les broches en haute impédance. Rejouer sous garde CPU avec `bash recalcul.sh`.

## Résultat de décision

Les [27 trajets](Trajets.csv) donnent sur D4 un écart de −9,959 mm par rapport à PCLK. Le [pire décalage temporel](Vol.csv) toutes voies confondues atteint 101 ps. Le [test de contrainte](Stress.csv) laisse au pire 29,082 ns à 10 MHz et 20,748 ns à 12 MHz parmi les 48 cas exploitables sur 54 par fréquence. À 24 MHz un cas passe à −85 ps. À 40 MHz aucun ne conserve une réserve positive. Commencer les futurs essais à 10 MHz de PCLK, en conservant la distinction avec XCLK à 24 MHz. Aucune fréquence n’est qualifiée tant que les six franchissements invalides restent inexpliqués.

Le trajet GPIO11 vers U161 atteint 31,18 mm avec quatre vias. De U161 à R32 puis de R32 à J2 on relève 1,78 et 18,24 mm. Les [résultats de couplage](../340-horloge/README.md) motivent une mesure aux deux bouts avec la nappe réelle avant de modifier les 22 Ω. Les [rappels SCCB](SCCB.csv) demandent jusqu’à 1,94 mA chacun. À 200 pF le front reste sous 257 ns. À 400 pF il atteint 513,5 ns et dépasse le repère rapide.

Les [projections](Projections.csv) permettent de suivre les contacts de couronne sans supposer que leurs centres coïncident avec les axes de piste. Les deux diagnostics conservés portent sur cette hypothèse initiale puis sur le tri de chemins à égalité. Les résultats proviennent de l’exécution corrigée. Voir [risques](AMDEC.csv).
