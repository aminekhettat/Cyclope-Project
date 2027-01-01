# H113 · Préparer la caméra au front descendant

**Décision.** Retenir le changement de front pour les prochains essais. Il corrige la libération tardive de GPIO12 sur les deux bancs sans ajout de pièce. Conserver le TPS3808 comme témoin de temporisation. Son surcoût, sa surface et la reprise observée sur défaut ne justifient pas son intégration au produit.

[Exigences](exigences.md) · [AMDEC](AMDEC.csv) · [Schéma RC](RC/DVP.pdf) · [Schéma temporisé](DVP.pdf) · [Synthèse des essais](verification.txt)

## 1. Modification commune à CYCLOPE_GEN3_HW

Sur [H112](../112-duree-confirmation/README.md), un niveau haut long sur GPIO38 pouvait armer RUN puis valider Q2 si GPIO12 remontait après le début de la confirmation. Câbler U111 en inverseur, avec A à la masse, B à V33 et C sur GPIO38 selon la table 7-1 du [SN74LVC1G97](https://www.ti.com/lit/ds/symlink/sn74lvc1g97.pdf). Relier 1D de U601 à V33 et 1CLK à ARM_N. EN_CORE bas maintient l’effacement. La première impulsion de préparation doit maintenant **se terminer** pour armer RUN. GPIO12 reste en drain ouvert sous DOVDD. U110 maintient la seconde bascule effacée tant que RUN ou GPIO12 est bas. D2 reste sur GPIO38.

Un seul niveau haut prolongé sans préparation laisse RUN bas durant sa montée. À la descente, RUN peut s’armer mais la sortie de reset reste inhibée. Une impulsion supplémentaire peut alors servir de confirmation. Vérifier l’état de RUN et effacer toute tentative avortée. La propagation des portes et les effets de simultanéité nécessitent un essai sur carte.

[20 scénarios rejoués à paramètres H112 identiques](temoin.csv). Seuls les deux cas GPIO12 tardif changent de classe. Les pics de RESETB passent de 2,885 et 2,674 V à 38 et 110 mV. La salve de 1 ms à 90 % continue d’activer le témoin RC au coin rapide. Le changement de front ne filtre pas les salves.

## 2. Deuxième option à nombre de poses égal

Supprimer R112, R113 et C112 du chemin de temporisation de H112. Installer U113 [TPS3808G30DBVR, sections 5, 6 et 7.3](https://www.ti.com/lit/ds/symlink/tps3808.pdf), son découplage C114 de 100 nF et une résistance de rappel R113 sur la sortie à drain ouvert CLK2. VDD et SENSE sont reliés à V33, MR à GPIO38, CT laissé ouvert. La tension nominale de déclenchement de 2,79 V ±1,5 % donne 2,748 à 2,832 V avant hystérésis. Cette surveillance intervient sous les 3 V de service du WROOM. Le G33, à 3,07 V ±1,5 %, atteint 3,116 V et peut donc se déclencher à 3,094 V. Le G01 imposerait un diviseur. Aucune de ces versions sur CLK2 ne garantit l’effacement de Q2.

La fiche indique 12 à 28 ms avec CT ouvert et 0,75 à 1,75 ms à 130 pF. La largeur de 1 ns sur MR et les délais de descente de 150 ns sur MR et 20 µs sur SENSE figurent en colonne typique. Ne pas traiter ces valeurs comme des garanties de détection. Les cas « fusion » supposent que le superviseur ne voit aucun des creux de la salve. Les cas interrompus supposent que les creux sont reconnus et que le délai repart de zéro.

Le [SN74LV4040A](https://www.ti.com/lit/ds/symlink/sn74lv4040a.pdf) a également été examiné sur fiche. À 24 MHz son dernier bit monte après 2 048 fronts, soit environ 85,3 µs. Son effacement actif haut demande de gérer la polarité et de respecter 5 ns avant le front descendant à 3,3 V. Un relâchement asynchrone n’en fait pas la preuve. Candidat non simulé et non retenu.

## 3. Résultats LTspice 26.2.1

Les six bancs donnent 222 lignes de scénarios, dont 112 pour [les deux polarités et deux délais](chrono.csv), 30 pour [les broches](entrees.csv), 20 pour [l’alimentation](alimentation.csv), 40 pour [la version 100 kΩ](cible.csv) et 20 pour le témoin RC. Modèles comportementaux à 27 °C. Les transitions internes du TPS3808 sont **précalculées dans banc.py** à partir de MR et de l’hypothèse de détection. LTspice calcule la sortie à drain ouvert, la montée sur CLK2, les bascules et la charge de RESETB. Aucune simulation transistor du superviseur ni validation des seuils du lot. Les scénarios SENSE imposent un événement au superviseur en supposant la logique encore alimentée. Cette hypothèse teste la rétention d’état. Elle ne modélise pas les états indéterminés du silicium pendant la chute.

|Épreuve|Résultat|
|---|---|
|CT ouvert et R113 de 100 kΩ|RESETB à 2,3 V après 12,001 à 28,010 ms depuis le début de la confirmation|
|Salve de 1 ms fusionnée|Aucune sortie sur CT ouvert. Une sortie au coin rapide avec CT de 130 pF|
|Salve de 15 puis 35 ms fusionnée|Respectivement un puis deux déclenchements sur deux avec CT ouvert|
|Trois commandes de 10 ms séparées par 100 µs reconnus|Aucune activation avec CT ouvert|
|GPIO38 coincé haut 31 ms avant la demande|Aucune activation pour les deux délais CT ouvert, le front étant déjà passé|
|GPIO38 coincé haut 1 ou 3 ms avant la demande|Activation indue dans les deux coins à CT ouvert|
|Creux de V33 après activation|RESETB reste haut malgré la descente de CLK2. Une horloge basse ne réinitialise pas une bascule|
|Retour de SENSE avec GPIO38 maintenu haut, GPIO12 relâché après arrêt et RUN encore haut|Réactivation au coin rapide avant extinction du cœur. Au coin lent le cœur est coupé avant expiration du délai|

L’essai de broche sous 60 pF et 135 Ω donne seulement 0,43 ns sous 0,3 VDD pour une commande basse de 10 ns. La détection réelle est inconnue. Avec une impulsion de 100 ns, le minimum simulé est 93,66 ns. Ces résultats justifient les deux hypothèses de fusion et de réarmement.

### Repos et perte d’alimentation

Avec 10 kΩ vers V33 et RESET actif, le rappel de CLK2 consomme jusqu’à 348 µA. Le raccorder à RUN annulerait ce terme au repos mais provoque un pic de 2,02 V au démarrage dans le cas de sortie initialement relâchée. Préférer pour les essais 100 kΩ vers V33, jusqu’à 35 µA, auxquels s’ajoutent jusqu’à 49,49 µA dans le rappel interne de MR avec commande basse. Ces valeurs excluent le courant interne du TPS3808 et le reste du produit. Le rappel R163 de 4,7 kΩ existant maintient MR flottant côté WROOM sous 0,221 V dans le modèle.

Le banc alimentation.py compare uniquement les rappels de 10 kΩ avec des constantes de chute de 1,6 et 16 µs et 15 ou 60 pF sur CLK2. Le modèle d’écrêtage à V33 + 0,3 V ne conduit pas dans ces cas. La nouvelle version retire le condensateur externe de 4,7 nF mais ne qualifie ni la disparition de V33 à 100 kΩ ni les retours des lignes reliées à DOVDD. Refaire la mesure sur tout le faisceau et contrôler l’effacement asynchrone.

## 4. Allocation CYCLOPE_GEN3_ESP32CAMSW

[Adaptateur de banc](depart.hpp). Le premier ordre de 0,5 à 1,5 µs se termine avec GPIO38 bas. Attendre la validité de PWDN et XCLK et vérifier 32 ms continues au niveau bas avant la confirmation. Garder les temporisations minimales de H60, notamment les 5 ms après stabilisation du cœur. Relâcher GPIO12 puis monter GPIO38 après 50 à 200 µs. Le maintenir 31 à 35 ms et vérifier une libération physique entre 12 et 28,1 ms après montée. Attendre ensuite les 20 ms requises après RESETB haut. Toute faute interdit la capture et appelle la coupure de H105. Le contrôle a posteriori ne protège pas d’une impulsion déjà émise.

[Résultats C++](essais.txt). 9 537 combinaisons logiques et 5 625 contrôles de limites dont 5 301 refus. Le modèle logique suppose la confirmation atomique et les mesures disponibles. Il ne prouve pas l’immunité électrique. L’adaptateur compilé pour ESP32-S3 occupe 516 octets de texte hors implémentation matérielle. Aucun déploiement.

## 5. Comparaison KiCad et coût

|Bloc de banc|Poses / codes|Rectangle de projection|Composants hors pose|Liaisons non routées|
|---|---:|---:|---:|---:|
|[RC inversé](comparaison.txt)|10 / 6|110,44 mm²|0,2566 à 0,4457 USD|27|
|[TPS3808 inversé](kicad.txt)|10 / 6|150,89 mm²|0,6821 à 1,3985 USD|31|

Les prix du RC reprennent le relevé H112. Le [relevé JLCPCB H113](catalogue.csv) distingue le G30 en SOT-23-6, le G33, le G01 et la capacité optionnelle. Les rectangles englobent les espaces libres et ne représentent pas une variation de surface minimale du produit. ERC, géométrie à 0,15 et 0,20 mm et parité passent pour les deux projections de quatre couches. Les passifs sont en 0402 ou 0603. J0 représente les interfaces du reste du produit.

Rejouer les générateurs banc.py, broches.py, alimentation.py, cible.py et temoin.py, puis les six .cir dans LTspice en mode batch. La première tentative ne sauvegardait pas CLK2 pour la mesure. Les deux bancs direct et inverse corrigés la sauvegardent. Comparer `python3 -B controle.py` à verification.txt et `bash test.sh` à essais.txt avec les outils Xtensa dans PATH. Rejouer kicad.py et temoin_kicad.py dans une copie avec KiCad 9.
