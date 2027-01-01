# H111 · Deux conditions pour libérer le reset OV3660

**Résultat de conception.** Le cas 12 de [H110](../110-effacement-gpio12/README.md) ne suffit plus à libérer RESETB avant la confirmation. Le circuit reste sensible à un relâchement tardif de GPIO12 et à une impulsion sur GPIO38 pendant la perte de GPIO12. Garder H111 comme banc, sans changement du produit ni routage.

[Exigences](exigences.md) · [Schéma](DVP.pdf) · [AMDEC](AMDEC.csv) · [Contrôles](verification.txt) · [Tests logiciels](essais.txt)

## 1. Câblage et séquence

Affectation à CYCLOPE_GEN3_HW. Conserver le [WROOM, la commande de veille et la porte XCLK de H60](../60-autorisation/README.md), puis la [porte locale de H109](../109-reset-local/README.md) entre Q2 et le transistor de RESETB. Conserver GPIO12 en drain ouvert, séparé du reset physique. Il reste rappelé par R110 de 4,7 kΩ au DOVDD commuté. Le rappel de 1,5 kΩ reste sur RESETB. Ne pas ajouter de tirage vers V33.

Les deux bascules [SN74HCS74](https://www.ti.com/lit/ds/symlink/sn74hcs74.pdf) sont alimentées par V33. Selon la table 7-1 du [SN74LVC1G97](https://www.ti.com/lit/ds/symlink/sn74lvc1g97.pdf), la sortie prend A si C est haut et B sinon. Les deux portes utilisées ici sont sous V33.

|Signal|Réalisation|Rôle|
|---|---|---|
|D1|U111 avec B à 1, A sur RUN et C sur GPIO12|Charger 1 si GPIO12 est bas, sinon conserver RUN|
|RUN|Q1 échantillonne D1 au front montant de GPIO38|Autoriser PWDN et XCLK. EN_CORE bas force RUN à zéro|
|CLR2_N|U110 avec B à 0, A sur GPIO12 et C sur RUN|Effacer Q2 dès que RUN ou GPIO12 retombe|
|CLK2|R112 de 4,7 kΩ et C112 de 4,7 nF à la sortie de U110|Retarder le front de lecture de GPIO38|
|Q2|D2 reçoit GPIO38|Autoriser la sortie de reset via H109 si le niveau lu est haut|

**Point important.** Le circuit lit le niveau de GPIO38 à un instant donné. Il ne vérifie pas la durée continue de l’impulsion. Sur arrêt, GPIO12 doit rester bas jusqu’à la chute de EN_CORE. RUN reste haut entre ces deux événements. Les deux commandes peuvent donc être coupées dans l’ordre prévu par H60. Si le logiciel est figé, il reste à assurer matériellement l’arrêt de XCLK et la remontée de PWDN.

## 2. Essais LTspice

[32 cas avec D1 à 1](arm.csv). Un front de préparation de 1 µs est suivi d’une confirmation longue. Sans premier front, le second arme lui-même RUN et RESETB monte dans les deux coins. Cette variante est écartée. [50 cas avec U111](condition.csv). Le nouveau protocole libère GPIO12 à 45 µs, puis élève GPIO38 à 47 µs. Les délais de préparation de la caméra sont comprimés pour le calcul. La première impulsion intervient de 5 à 6 µs. Les temps de maintien du banc diffèrent légèrement du contrat logiciel ci-dessous.

|Scénario|Résultat dans les deux coins avec U111|
|---|---|
|Préparation et confirmation|RESETB à 80 % après 13,08 à 33,37 µs depuis le relâchement de GPIO12|
|Parasite de 500 ns juste avant la commande GPIO38 de confirmation|Même instant de sortie à la précision du banc. Le parasite seul ne couvre pas le front de CLK2|
|Pas de préparation, GPIO12 relâché avant la confirmation|RUN reste bas et RESETB reste sous 110 mV|
|Pas de préparation, GPIO12 relâché **après** le front GPIO38|RUN monte et RESETB est libéré à tort|
|GPIO12 bloqué bas ou GPIO38 bloqué bas|Pas de libération|
|GPIO38 bloqué haut dès la première impulsion|La libération de GPIO12 suffit ensuite. Détecter le blocage avant cette étape|

[40 cas de reprise](reprise.csv). Le troisième banc impose directement la sortie de U110. Après un intervalle bas de 5 ou 20 µs, CLK2 n’est pas réarmé dans les deux coins. À 40 µs, une commande GPIO38 tardive de 10 µs manque la lecture dans le coin rapide. À 150 µs, la tension résiduelle maximale simulée est de 5,05 mV. Lorsque RUN est retombé ou lorsque GPIO38 reste bas, les vingt scénarios correspondants n’autorisent aucune reprise. Si RUN est toujours haut et que les deux commandes reviennent, une nouvelle libération est possible.

Les trois bancs utilisent LTspice 26.2.1 à 27 °C. Bascules fonctionnelles de délai 40 ns, portes idéalisées, transistors remplacés par des interrupteurs de 20 et 65 Ω. La colonne run est la valeur logique à 110 µs, avant la suppression de EN_CORE à 176 µs. Les tensions avant, actif et apres sont les maxima de RESETB sur les intervalles 0–44, 44–99 et 101–175 µs. Ces modèles ne simulent ni la métastabilité ni les rampes d’alimentation. La chaîne analogique H109 et les signaux PWDN et XCLK ne sont pas inclus dans ces trois calculs.

## 3. Fenêtre de commande et contre-exemples

[1 536 combinaisons analytiques](fenetre.csv). V33 de 3,094 à 3,465 V, DOVDD de 2,673 à 2,884 V, résistances à 1 %, condensateur à 5 %, impédance de pilote de 0 ou 150 Ω. Les seuils de 1,20 à 2,32 V pour CLK2 et de 1,87 à 2,20 V pour GPIO12 sont des hypothèses de sensibilité. Les fiches ne bornent pas ces valeurs pour chaque tension de la carte. La charge suit la loi exponentielle RC. Les courants supposés de 2 µA sur GPIO12 et 5 µA sur CLK2 et une tension basse résiduelle de 0,1 V sont inclus.

En conservant 150 µs de décharge, CLK2 monte entre 8,06 et 36,74 µs après U110 dans cette enveloppe. Sans rappel interne GPIO12, la demande franchit son seuil en moins de 0,50 µs. Avec 10 kΩ parasites à la masse, le seuil est inaccessible dans 384 cas sur 512. Désactiver les rappels internes et contrôler l’état avant le démarrage. La limite de 24 ns utilisée autour du front pour le balayage est un repère de préparation de donnée à 2 V dans la fiche de U601. Cette exclusion symétrique est une précaution de calcul.

[Balayage temporel](perturbation.csv) de quatre instants de lecture et cinq largeurs d’impulsion, par pas de 100 ns. Lorsque GPIO12 est maintenu bas, aucun des 9 420 cas de perturbation sur GPIO38 ne libère Q2. Lorsque GPIO12 est perdu pendant que RUN est haut, 1 250 coïncidences donnent une libération indue et 18 sont trop proches du front pour conclure. Même une impulsion de 500 ns suffit dans 18 cas. Le scénario arrêt répète la même condition électrique avant disparition du cœur. Ces décomptes ne sont pas des probabilités. **Le prochain essai doit vérifier une durée minimale de confirmation**, en tenant compte du coût et du risque de retour de courant.

## 4. Contrat logiciel de banc

Affectation à CYCLOPE_GEN3_ESP32CAMSW. Le [prototype](depart.hpp) demande une autorisation à usage unique après extinction confirmée. Garder l’acquisition et le SCCB inhibés jusqu’à la validation finale.

1. Maintenir GPIO12 bas et GPIO38 bas, vérifier les rails et laisser CLK2 se décharger au moins 150 µs. Conserver les 5 ms après stabilité du cœur.
2. Préparer GPIO13 bas, donner une impulsion de 0,5 à 1,5 µs sur GPIO38 puis vérifier son retour bas, RUN haut, Q2 bas et PWDN effectivement bas. Démarrer XCLK. Attendre au minimum 1 ms après PWDN et 2 ms de XCLK valide.
3. Vérifier de nouveau les conditions physiques. Relâcher GPIO12 puis monter GPIO38 après 1,5 à 3 µs et le maintenir 45 à 60 µs. Vérifier la libération de RESETB, attendre 20 ms après son niveau haut et confirmer les états. Une lecture de GPIO12 seule ne suffit pas.
4. En cas d’écart, suivre la coupure de H105, interdire les reprises automatiques et journaliser le défaut.

[Essais hôte](essais.cpp) de 7 936 combinaisons et 375 contrôles de limites dont 321 refus. Le modèle logique suppose la forme d’onde de confirmation atomique et ne détecte pas les perturbations internes à cette étape. Il suppose aussi les mesures physiques disponibles, la coupure réussie et la détection des erreurs. Le test après coup d’une durée erronée ne peut pas empêcher l’impulsion déjà émise. L’adaptateur Xtensa de 438 octets reste sans implémentation matérielle ni déploiement.

## 5. Coût, intégration et rejeu

Le [banc KiCad](kicad.txt) contient neuf placements et cinq codes [relevés chez JLCPCB](catalogue.csv), pour 0,2558 à 0,444 USD hors pose. Les six passifs sont en 0402 ou 0603. Le rectangle de 110,44 mm² inclut les espaces libres de la projection. U601 et C601 sont repris de H60. Le supplément face à H60 avec maintien H109 est donc de sept placements sur cette feuille. Les deux circuits 1G97 sont des SOT-23-6. Le schéma représente les interfaces du reste du produit par J0. Les 45 broches sont vérifiées. ERC, géométrie à 0,15 et 0,20 mm et parité passent, 26 connexions restent à router sur la projection à quatre couches. Le montage réel, les retours hors alimentation et le placement global restent ouverts.

Lancer banc.py, condition.py et reprise.py avec Python 3, puis les trois .cir avec LTspice en mode batch. Exécuter `python3 -B controle.py` et comparer à verification.txt. Lancer `bash test.sh` avec g++, xtensa-esp32s3-elf-g++ et xtensa-esp32s3-elf-size sur PATH et `python3 -B kicad.py` avec KiCad 9 dans une copie.
