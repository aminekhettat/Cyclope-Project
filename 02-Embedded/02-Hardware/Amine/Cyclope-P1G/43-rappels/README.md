# 43 · Empêcher une commande parasite au retour du 5 V

**Choix de prototype** — Monter deux [680 Ω C25130](https://jlcpcb.com/partdetail/C25130) en R102 et R402 sur la [carte principale](KiCad/R680/Principal.kicad_pro). Le [catalogue](catalogue.csv) les indiquait disponibles à la date du relevé. L’ESP32-S3 et le routage restent identiques. Les 25 connexions ouvertes interdisent la fabrication. Le défaut IN10 reste ouvert.

## Que se passe-t-il pendant le reset ?

Quand le TCA9538 libère ses sorties, les résistances ramènent EN1 et la grille de Q401 à la masse. Une fuite vers le 5 V s’y oppose. Avec 10 kΩ de fuite et 680 Ω à +1 %, on estime 5,25 × 686,8 / (10 000 + 686,8) ≈ 0,337 V avant les courants de fuite internes. [TI fixe le niveau bas de EN1 à 0,4 V maximum et le niveau haut à 1,4 V minimum](https://www.ti.com/lit/ds/symlink/bq24074.pdf). EN1 sélectionne la limite d’entrée. L’autorisation de charger dépend aussi de CE et l’allumage dépend du verrou.

|Rappel|EN1 maximal 12 µs après libération, fuite 10 kΩ|Cas conformes sur 16|Courant maximal du rappel à 3,6 V, hors défaut|
|---|---:|---:|---:|
|10 kΩ initial|2,648 V|0|0,364 mA|
|1 kΩ|0,483 V|8|3,64 mA|
|680 Ω|0,339 V|16|5,35 mA|

[192 simulations](rappel43.csv) couvrent deux tensions de sortie, deux sources de fuite, deux tolérances, deux résistances de pilote et quatre isolements pour trois valeurs. La commande haute et les deux états de repos sont vérifiés. À 1 kΩ de fuite, aucune variante ne passe. Le modèle résistif exclut les diodes de protection et l’injection vers V33 éteint. Les résultats hors rails indiquent un danger et ne prédisent pas la tension réelle.

## La commande STOP conserve-t-elle assez de tension ?

Le [TCA9538](https://www.ti.com/lit/ds/symlink/tca9538.pdf) garantit au moins 2,6 V à 8 mA sous 3 V. La pente équivalente de 50 Ω sert à estimer le comportement. Les 200 Ω simulent un pilote dégradé. À 680 Ω, la grille atteint au moins 2,79 V dans la première hypothèse. La dissipation de chaque rappel peut atteindre 19,3 mW à 3,6 V. Ne maintenir STOP que le temps nécessaire. Vérifier la consommation USB500 en charge et au démarrage.

[384 simulations de MR_N](stop43.csv) croisent deux valeurs à −1 %, deux pilotes, deux seuils de transistor, deux alimentations, deux rappels internes du [TPS3808](https://www.ti.com/lit/ds/symlink/tps3808.pdf), deux fronts et six situations. Avec 680 Ω et 50 Ω, les 16 cas sans défaut passent les quatre contrôles. À 200 Ω, huit commandes sur seize échouent, également avec 1 kΩ. Le montage mixte n’apporte donc aucun succès supplémentaire dans cet essai. R402 ouverte empêche la libération, le fil coupé interdit l’arrêt et une fuite de 100 kΩ vers la masse sur MR_N invalide le repos. Le transistor est un interrupteur à seuil. Il faut relever son courant réel à chaud et à froid.

## Reproduire et décider

1. Exécuter python3 variantes.py dans ce dossier avec un chemin temporaire vide comme argument. Les rapports ERC et DRC portent les noms R1000, Mixte et R680. Les trois donnent 0 erreur ERC, 0 écart de parité, 0 violation géométrique et 25 liaisons manquantes.
2. Lancer [rappel43](rappel43.cir) et [stop43](stop43.cir) en mode batch LTspice. Exécuter python3 essais.py, puis controle.py et mesurer.py sous Python avec pcbnew et Shapely. Les [liaisons](interfaces.csv) et la [nomenclature globale](ensemble.csv) distinguent les trois cartes.
3. Sur émulateur limité en courant, injecter les fuites séparément, surveiller EN1, CE, STOP, MR_N, V33 et le courant. Produit éteint, exiger zéro démarrage USB. Produit allumé, vérifier arrêt puis réarmement uniquement par action volontaire. Tester aussi la rupture de R402 et la perte I²C. Maintenir IN9 et IN10 ouverts jusqu’aux essais et à la définition d’un arrêt indépendant.
