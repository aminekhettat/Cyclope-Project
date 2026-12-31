# H22 · Réinitialisation, carte vierge et perte du 3,3 V

**Décision à l’issue des 240 essais LTspice.** Écarter le MAX811T seul comme protection contre les redémarrages. Une tension qui revient suffit à libérer CHIP_PU. Conserver cette variante comme témoin pour étudier une coupure mémorisée dans le domaine SYS. Ne pas modifier le produit sur cette base.

[Schéma du banc](Reset.pdf) · [Mesures](bilan.txt) · [AMDEC](AMDEC.csv) · [Extinction H21](../21-extinction/README.md)

## Proposition évaluée

Le [MAX811TEUS+T](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX811-MAX812.pdf) U221 surveille V33 et pilote CHIP_PU en push-pull. R14 devient un rappel bas de 100 kΩ pour le domaine inférieur à 1 V. C12 devient un découplage 100 nF sur V33. PG du [TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf) commande MR directement. Son rappel interne de 10 à 30 kΩ rend R11 facultative. Ce choix retire PG de GPIO40 pour éviter qu’un pilotage JTAG ou logiciel ne déclenche la remise à zéro. Vérifier la réaffectation de GPIO40 avant de monter R221.

Sur [Ac et B de H19](../19-monocarte/nomenclature.csv), remplacer R11 par U221 et ajouter R221 porte le total provisoire à 117 poses, sans nouveau code pour ce changement seul. Le [C7272](https://jlcpcb.com/partdetail/C7272) est déjà utilisé par U81. Prix indicatif H19 de 0,2622 à 0,5456 USD par U221. Les [six poses](nomenclature.csv) du banc incluent les pièces existantes. Le rectangle de 45,54 mm² est un placement isolé. Le bilan ne comprend ni la résolution des défauts ni les variantes de pont R9/R10 H21. L’objectif de réduction reste ouvert.

## Résultats et limites

Modèles comportementaux LTspice 26.2.1, sans macromodèle constructeur du superviseur. Les grilles associent certains paramètres et ne couvrent pas toutes les combinaisons. Aucune mesure physique.

* [96 essais service](service.csv). À 3,16 ou 3,6 V, 30 à 400 pF, fuite 3 µA, MR franchit 70 % en 13,60 µs au plus sans R11. Courant maximal simulé de 0,321 mA. Avec 4,7 kΩ, 1,74 µs et 1,008 mA. Un point bas idéal à 3,6 V pourrait même tirer 1,134 mA, au-delà du point de spécification PG à 1 mA. Le délai de 140 à 560 ms est imposé dans ce banc après commande, indépendamment du temps de montée de MR. PG n’est pas garanti pour toutes les combinaisons VIN et VOUT au démarrage.
* [108 chutes](chute.csv). Pente linéaire de 3,3 à 2,7 V sur 20 µs à 10 ms. La marge mesure le temps entre CHIP_PU sous 25 % de V33 et V33 sous 3 V. Avec EN maintenu, 33 échecs sur 54, jusqu’à 20,74 µs de retard. Avec signal PG supposé bas 14 µs après ordre de coupure, 9 sur 54. Cette valeur typique en sous-tension ne garantit pas la réaction à EN. Le seuil T de 3 à 3,15 V et les délais de 20 µs et 0,5 µs utilisés pour VCC et MR ne garantissent pas une coupure anticipée. Commander RESETB caméra et inhiber MCLK avant la chute lors d’un arrêt volontaire.
* [36 reprises](reprise.csv). Le modèle de détection filtre un creux selon une constante de 20 µs. Les 12 creux de 2 µs passent inaperçus. Après 10 ou 800 ms à 2,7 V, le superviseur seul réautorise 12 démarrages sur 12 avant tout nouvel appui. Avec la mémoire idéale, zéro sur 12, y compris touche bloquée. Les quatre nouveaux appuis après relâchement sont acceptés. Cette mémoire représente une exigence logique, sans circuit validé. V33 reste imposé. La perte totale de SYS, le branchement USB, les rebonds et les défauts avant le premier démarrage restent à tester avec le verrou réel. Le banc observe une autorisation, sans exécution du processeur.

## Procédure de programmation à vérifier

Sur batterie, placer TP3 à la masse par 220 Ω avant l’appui volontaire. Maintenir GPIO46 bas par R27. Observer TP4 avec une sonde haute impédance sans jamais le court-circuiter. Attendre au moins 3 ms après le front haut réellement observé avant de libérer TP3. Laisser USB seul incapable de provoquer la mise en marche. Contrôler ensuite le téléchargement ROM sur GPIO19/20 et le débogage USB Serial/JTAG. Répéter sur carte vierge puis programmée. Vérifier la configuration des eFuses et GPIO3 avant essai, sans écriture irréversible. Voir [démarrage Espressif](https://docs.espressif.com/projects/esptool/en/latest/esp32s3/advanced-topics/boot-mode-selection.html) et [contraintes ESP32-S3](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf).

Les scènes 0 à 5 représentent TP3 libre puis 30, 220, 1000, 4700 et 10000 Ω vers la masse. À 220 Ω, GPIO0 atteint 2,87 % de V33 avec rappel interne supposé de 30 kΩ. À 4,7 kΩ il atteint 38,7 %, état indéterminé. Scène 6, masse décalée de 650 mV, jusqu’à 22,85 %. Scène 7, conflit de 10 kΩ vers V33 sur GPIO46, 47,43 %. Ces mesures statiques ne démontrent ni énumération USB ni écriture flash.

## Reproduction et contrôle KiCad 9.0.8

Exécuter chaque .cir par LTspice -b, normaliser les chemins des journaux, puis lancer python3 controle.py, python3 schema.py et python3 placement.py depuis ce dossier. Le script de schéma garde et vérifie l’unique erreur [ERC](erc.rpt) sur MR. KiCad ne reconnaît aucun pilote actif entre le drain ouvert virtuel et cette entrée avec rappel intégré. Conserver le type entrée pour la revue. Les 21 connexions logiques sont contrôlées dans le XML, dont sept sur l’interface virtuelle. [DRC et parité](drc.rpt) sur projection temporaire monocarte de 42 × 19 mm, quatre couches, cinq passifs 0402. Zéro violation géométrique ou de parité, sept liaisons non routées, code DRC 5. Aucune validation complète PCBA, 3D ou CEM.
