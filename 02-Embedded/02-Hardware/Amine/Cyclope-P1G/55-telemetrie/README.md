# 55 · Température du pack et information de charge

**Décision pour les essais** — Conserver le comparateur externe. Demander une protection thermique autonome au fournisseur du pack. Utiliser les rappels de 2,2 kΩ pour les deux indicateurs. L’état réel du courant batterie reste à mesurer. La carte ne doit pas être commandée, portée ni reliée à une cellule ou à la caméra.

[Projet KiCad](KiCad/Telemetrie/Principal.kicad_pro) · [Schéma](Schema.pdf) · [Nomenclature des trois cartes](ensemble.csv) · [Banc ESP32-S3](BancJauge/BancJauge.ino) · [Résultats LTspice](bilan.txt) · [Essais à conduire](qualification.csv)

## 1. Comprendre la limite des deux indications

Le [BQ24074 de TI, §9 sur la surveillance de la température du pack](https://www.ti.com/lit/ds/symlink/bq24074.pdf) peut suspendre la charge sur défaut TS et conserver CHG bas. PG bas signifie que le chargeur détecte une source valide. Deux situations physiques, charge effective et suspension thermique interne, peuvent donc donner exactement les mêmes bits. Le [MAX17048](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX17048-MAX17049.pdf) fournit une tension et une estimation de charge. Il ne mesure pas directement le courant signé du pack. Une différence de pourcentage sur deux lectures ne permet pas de trancher.

|PG_N|CHG_N|Sens proposé pour l’annonce|
|---|---|---|
|1|1|Pas de source valide détectée. Un câble peut être présent.|
|1|0|Signaux incohérents. Ne pas annoncer de charge.|
|0|1|Alimentation détectée, charge non signalée. Ne pas annoncer une batterie pleine.|
|0|0|Alimentation détectée, charge à confirmer.|
|Indéterminé ou lecture invalide|Toute valeur|État de charge indisponible.|

Le statut positif de charge demandé en F8 reste **non démontré**. Pour le qualifier, confronter ces bits au courant bidirectionnel mesuré côté cellule, en distinguant courant de charge, courant système et courant d’entrée. L’indication doit rester indisponible si le résultat est ambigu. Le système arrêté ne doit pas se réveiller pour émettre cette information.

## 2. F1 et F5 · Couple chargeur et sonde

Le [banc de sonde](sonde55.cir) fait varier la résistance à 25 °C de 9,9 à 10,1 kΩ, B parmi 3380, 3435 et 3950 K, la polarisation entre 72 et 78 µA et deux paires extrêmes de seuils internes. La fenêtre externe utilise ici les seuils nominaux de 0,422 et 1,807 V. Les dispersions de cette fenêtre sont traitées dans le [lot 09](../09-temperature/README.md).

|État après un départ à 25 °C|Coupure interne modélisée sur 24|Demande externe d’arrêt sur 24|
|---|---|---|
|25 °C|0|0|
|45 °C|2|24|
|50 °C|14|24|
|60 °C|24|24|
|0 °C|19|24|
|−10 °C|24|24|
|Sonde en court-circuit ou ouverte|24 pour chacun|24 pour chacun|
|Sonde décollée restant à 25 °C malgré une cellule chaude|0|0|
|60 °C avec résistance de contact de 2 kΩ|2|24|

Les [240 résultats](sonde55.csv) sont des cas de sensibilité. La loi utilisée est R = R25 × exp[B × (1/T − 1/298,15)] avec T en kelvins. L'inversion donne un seuil chaud interne de 43,40 à 56,10 °C et un seuil froid de −1,96 à 5,41 °C. La plage 0 à 45 °C reste une hypothèse tant que le pack n'est pas choisi. La sonde réelle exige la courbe R(T) du fabricant.

Le modèle impose une polarisation en charge, une limitation hypothétique de TS à 3,3 V et une qualification nominale de 50 ms pour un défaut persistant. Il maintient CHG et PG bas pour illustrer la suspension native sans intervention de CE_N. Il ne calcule pas le courant de cellule et ne prédit pas CHG une fois CE_N levé par U103. L'essai de polarisation de TS avec CE_N haut reste indispensable pour IN12. Le découplage mécanique d'une sonde unique peut neutraliser les deux décisions, même sans défaut électrique.

**Exigence proposée au fournisseur du pack** — Documenter une coupure de charge sur température indépendante de la CTN exposée sur J3, son point de mesure, les tolérances, le délai, le réarmement et le comportement si la sonde est ouverte ou en court-circuit. Obtenir aussi les limites de charge et décharge, la référence de protection, le plan coté avec gonflement admissible et la courbe de capacité sous le profil réel. Vérifier la décharge utile pendant deux heures et la disponibilité de la protection à l’arrêt. Sans ces données, E3, TH1, TH2 et la perte commune de mesure restent ouverts.

## 3. F8 · Choix de R111 et R112

Sur le [témoin 54](../54-reprise/README.md), les deux sorties à drain ouvert ont des rappels de 10 kΩ. La variante 55 les remplace par deux [0402WGF2201TCE, C25879](https://jlcpcb.com/partdetail/C25879), déjà sur la carte et indiquées disponibles lors du [relevé](catalogue.csv). Le coût haut relevé augmente de 0,0002 USD pour la paire, hors assemblage. Les 176 positions codifiées utilisent toujours 58 références.

Une fuite de 10 kΩ vers la masse sur une ligne relâchée donne 0,50 × V33 avec le rappel initial et 0,820 × V33 avec le nouveau. Les seuils haut et bas retenus valent respectivement 0,75 et 0,25 × V33 sur [GPIO41 de l’ESP32-S3](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf) et 0,80 et 0,20 × V33 sur [P7 du TCA9538 à partir de 3 V](https://www.ti.com/lit/ds/symlink/tca9538.pdf). Entre les seuils, aucune lecture n'est garantie.

|Fuite simulée sur chaque ligne|10 kΩ, mesures conformes par ligne sur 96|2,2 kΩ, mesures conformes par ligne sur 96|
|---|---|---|
|1 GΩ ou 100 kΩ|96 pour chacune|96 pour chacune|
|22 kΩ ou 10 kΩ|48 pour chacune|96 pour chacune|
|2,2 kΩ ou 1 kΩ|48 pour chacune|48 pour chacune|

La comparaison à 9 µs après changement utilise [576 cas à 10 kΩ](dispersion55.csv) et [576 à 2,2 kΩ](rappels55.csv), mêmes paramètres à ±1 %, V33 entre 3 et 3,6 V, sorties résistives de 25 et 80 Ω. La charge capacitive estimée utilise 0,2 pF/mm, 1 pF par via et 10 ou 50 pF supplémentaires. Le [témoin élargi](temoins55.csv) explore aussi 200 Ω sans dispersion des rappels. Le premier échantillon à 500 ns décrit une transition imposée, sans délai interne du chargeur. Le comptage inclut les états actifs bas et les lignes relâchées.

Le pire courant de rappel calculé à 3,6 V est 1,66 mA par sortie, sous le point de caractérisation TI de 5 mA à 0,4 V maximum. À 3,3 V avec les deux sorties basses, le surcoût maximal nominal est proche de 7,7 mW. Ces rappels sont alimentés par V33 et doivent être éteints à l'arrêt. Tester toute réalimentation parasite. Cette adaptation ne qualifie ni l'étanchéité ni l'immunité ESD.

## 4. F8 · Banc logiciel isolé

La [lecture C++](BancJauge/lecture.h) emploie GPIO47 pour SDA, GPIO48 pour SCL, GPIO41 pour PG et GPIO39 pour le reset de l'extension. Le programme force un reset de U401 au démarrage puis le libère. Il exige ensuite tous les ports en entrée et aucune inversion. Il ne programme ni les sorties, ni USB500, ni STOP. La lecture de P7 acquitte potentiellement l'interruption de l'extension. Le banc doit être seul sur le bus. Le micrologiciel applicatif aura besoin d'un pilote partagé avec les commandes caméra.

- Le TCA9538 à 0x70 fournit CHG_N par le bit 7 du registre 0. Une transition de PG entre les deux lectures invalide le statut. Trois échantillons consécutifs sont requis pour une indication stable. Une interruption de plus de 1,5 s redémarre la qualification.
- Le MAX17048 à 0x36 fournit VCELL et SOC par les registres 0x02 et 0x04, octet fort en premier. Les échelles sont 78,125 µV et 1/256 %. Par choix de banc, les valeurs hors 2 à 4,5 V ou dépassant 100 % sont signalées indisponibles. Ce filtrage ne valide pas la présence d'une cellule et ne remplace pas l'étalonnage.
- Les erreurs de bus invalident séparément les données concernées. Les [tests hôtes](test.txt) couvrent les combinaisons logiques, les erreurs, les mots de jauge et le débordement temporel. La [compilation Arduino ESP32-S3](compilation.txt) est réussie. Aucun flash, aucune lecture physique et aucune annonce sur téléphone n'ont été effectués. L'exemple est autonome sur BG_WORK. La branche ESP32CAMSW observée au commit 756007d9 ne contient pas de pilote nommé MAX17048 ou TCA9538 dans les fichiers C++ et Arduino examinés.

## 5. Reproduire et contrôler

Le [contrôle](controle.py) vérifie que seules R111 et R112 changent dans la nomenclature, que les connexions de la jauge et les seize signaux caméra correspondent au schéma et au PCB, et que le fichier PCB reste identique après neutralisation des deux valeurs. [ERC](Telemetrie-erc.rpt), [DRC et parité](Telemetrie-drc.rpt) sous KiCad 9.0.8 sans erreur ni connexion ouverte. Les [sondes](../54-reprise/Points.html) et l’[assemblage](../54-reprise/Cyclope-Reprise.blend) sont géométriquement inchangés.

Depuis ce dossier, le premier script reconstruit dans un dossier neuf. Les autres contrôlent la version archivée. Exécuter les quatre fichiers .cir dans LTspice 26.2.1 avant essais.py pour renouveler les journaux. Utiliser le cœur Arduino ESP32 4.0.0 pour la compilation.

```bash
python3 preparer.py "$(mktemp -d)/Telemetrie"
python3 controle.py
python3 essais.py
bash tester.sh
bash compiler.sh
```
