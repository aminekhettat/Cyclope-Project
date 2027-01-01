# H90 · Arrêt volontaire de la caméra en liaison directe

[Audit du pilote lié au firmware WROOM](pilote.md) · Direction de dix sorties de données et force 4× détectées dans la table, à confirmer sur matériel.

**Proposition pour le banc.** Après la dernière trame, imposer le niveau bas côté OV3660 puis activer les rappels internes du WROOM vers la masse sur les onze entrées vidéo uniquement. Conserver les quatre rappels externes de commande au DOVDD commuté. Cet essai n’ajoute aucune pose. Il concerne l’arrêt normal avec alimentation stable et logiciel disponible. La perte brutale d’un rail, la veille profonde et le démarrage sans firmware restent ouverts.

[Exigences](exigences.md) · [AMDEC](AMDEC.csv) · [Code SCCB](ov3660_repos.hpp) · [Code GPIO](rappel_s3.cpp) · [Résultats](bilan.txt)

## 1. Séquence proposée

1. CYCLOPE_GEN3_ESP32CAMSW. Après la dernière image, arrêter l’acquisition et libérer le périphérique de réception sans arrêter XCLK ni SCCB. Garder les onze GPIO en entrée, sans rappel haut. Exclure les accès concurrents. Confirmer les rails et la disponibilité du bus pendant toute l’opération.
2. Appeler le banc de repos uniquement sur un module dont le câblage et la direction ont été confirmés. Vérifier l’identité 0x3660 et l’état initial. Précharger les registres de données à zéro, sélectionner le niveau forcé sur PCLK, HREF, VSYNC et les données, puis contrôler deux fois les broches. Les changements ne sont pas simultanés. Ne plus capturer pendant cette phase.
3. En liaison directe vérifiée, appeler rappel_video en mode repos pour placer les entrées en rappel bas. Vérifier chaque code de retour. Confirmer l’état bas physiquement, puis reprendre la séquence H85 avec RESETB bas, XCLK arrêté à zéro, PWDN relâché et coupure du cœur avant l’analogique et les E/S. Si l’essai sur banc confirme que la nappe est en haute impédance, comparer aussi un délai de 10 µs entre libération des lignes et décroissance de DOVDD. Ne pas modifier les délais obligatoires du capteur.
4. Si le dialogue échoue, interrompre les essais de configuration, invalider l’image et rejoindre l’arrêt matériel prévu. Prévoir un délai global et un délai par transaction dans le pilote. Aucun nouvel essai SCCB sur rail instable. Enregistrer le motif après stabilisation. La mise au repos des broches ne doit jamais bloquer l’arrêt forcé.
5. Avant toute réinitialisation de la caméra, désactiver les rappels vidéo en configuration entrée, vérifier les onze résultats, remettre les sélections à leur état normal par réinitialisation et vérifier le mode. Interdire l’acquisition après erreur. Ne jamais associer cette méthode aux entrées à maintien de H89.

## 2. Brochage et contrôle des registres

Le [dessin IADIY DCM3M120M7, page 3](https://www.iadiy.com/image/catalog/IADIY/products/camera-module/fpc-dvp-camera-module/DCM3M120M7/fpc-dvp-camera-sensor-module-DCM3M120M7.pdf#page=3) nomme huit lignes D0 à D7 sur J2. Le [capteur, tableaux 2-5 et 7-1](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/OV3660_datasheet.pdf) comporte dix données. Le dessin ne suffit pas à prouver la correspondance électrique. Ne pas déduire le mode du seul nom D0. Par défaut, sans accord explicite du banc, le code refuse l’accès.

|Sorties du silicium à confirmer|Masque du premier registre|Masque du second registre|
|---|---|---|
|D7 à D0 et trois synchronisations|0x73|0xFC|
|D9 à D2 et trois synchronisations|0x7F|0xF0|
|D9 à D0 et trois synchronisations|0x7F|0xFC|

Le dernier profil exige la validation des dix sorties, y compris les deux absentes du connecteur. La routine ne change aucune direction. Elle compare 0x3017 et 0x3018 au profil autorisé, lit les valeurs 0x301A/B et les sélections 0x301D/E, préserve les bits hors masque et relit chaque écriture. Elle vérifie les niveaux sur 0x3051/52. La confirmation logique doit être complétée par une mesure électrique. Après une erreur, une écriture peut déjà avoir eu lieu. Le redémarrage demande une initialisation complète.

La transaction comporte au maximum seize lectures et quatre écritures de registres. Avec adresse de registre sur deux octets, cinq octets par lecture et quatre par écriture, prévoir environ 864 cycles de bus, soit 8,64 ms à 100 kHz ou 2,16 ms à 400 kHz hors surcoûts, si ces cadences sont validées. Cette durée excède les délais H87 en défaut. Le pilote réel devra imposer les délais et fournir les méthodes du bus. Aucun accès à une carte physique n’a été réalisé.

## 3. Simulation des entrées en haute impédance

Le [WROOM, caractéristiques DC](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) indique 45 kΩ typiques pour le rappel interne. Les bornes 100 et 220 kΩ sont des sensibilités, sans garantie constructeur. Le cas à 10 MΩ représente un rappel perdu. Les GPIO vidéo correspondent à [H85](../85-ov3660/interface.csv). Utiliser les [API GPIO ESP-IDF](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/gpio.html) dans un contexte où le pilote ne modifie plus les broches. Vérifier la rétention pendant reset et veille sur matériel.

[Premier banc](disparition.csv). Chaque cas représente une ligne initialement à 2,8 V avec 8 à 60 pF. Une source de 85 Ω décharge la ligne avant libération. À 60 pF, 20 ns suffisent dans ce modèle pour descendre à 55 mV. Une fuite de 1 µA peut ensuite ramener une ligne de 30 pF au-delà de DOVDD + 1 V en 31,6 µs en l’absence de rappel efficace. Le calcul RC de la tension de libération concorde à moins de 1 mV. Le délai de 20 ns illustre la constante de temps électrique. Il ne prescrit pas une attente dans le logiciel.

[Deuxième banc](rappels.csv). LTspice 26.2.1, 24 combinaisons et quatre comparaisons par combinaison. Capacité de ligne de 8, 30 ou 60 pF, fuite positive imposée de 1 ou 5 µA. DOVDD décroît depuis 2,8 V avec une constante de 1 ou 150 µs. Valeurs ci-dessous pour 60 pF, fuite de 5 µA et décroissance rapide. Chaque valeur est le maximum de Vbroche − DOVDD pendant la simulation.

|Rappel|Départ haut sans attente|Départ haut, attente de 10 µs|Départ à 0,1 V|
|---|---:|---:|---:|
|45 kΩ|1,083 V|0,227 V|0,225 V|
|100 kΩ|1,787 V|0,674 V|0,500 V|
|220 kΩ|2,321 V|1,638 V|1,100 V|
|10 MΩ|3,280 V|3,280 V|3,280 V|

Le maximum absolu du tableau 8-1 est DOVDD + 1 V. Cette limite ne définit pas un courant d’injection admissible. À 5 µA, maintenir moins de 0,3 V à l’équilibre exigerait moins de 60 kΩ. La valeur de 0,3 V sert de seuil d’alerte pour une conduction éventuelle. Ni la diode ni sa tension de seuil ne sont garanties. Les résultats sont des scénarios sans clamp, avec une source de fuite limitée près de 3,3 V. Tester les deux polarités, les onze voies simultanées et les états de veille. Les quatre commandes et l’effondrement du 3,3 V exigent encore les protections étudiées en H87.

[Contre-calcul](ecarts.csv). Comparaison à la solution exponentielle de deux circuits RC sur 1 ms, hors le cas non linéaire de 10 MΩ. Écart maximal de 3,54 mV sur 72 points, même classement vis-à-vis de 1 V. Le cas à 45 kΩ, 60 pF et 1 µA dépasse la limite de seulement 2,9 mV dans le calcul analytique. Le traiter comme critique vu l’incertitude.

## 4. Vérifications et limites

Les tests C++ sur hôte couvrent trois profils fictifs, 768 configurations, 252 refus ou interruptions, puis deux changements de polarisation, six refus et 66 erreurs GPIO. Compilation objet Xtensa ESP32-S3 avec les en-têtes esp32s3-libs 4.0.0. Les tailles de 543 et 218 octets de texte excluent les fonctions externes. Le code est un banc autonome destiné à la branche CYCLOPE_GEN3_ESP32CAMSW. Il reste à l’intégrer au pilote et à le valider sur le WROOM imposé. Aucun binaire chargé. Aucun schéma modifié.

Sur copie, exécuter `bash test.sh` avec g++, xtensa-esp32s3-elf-g++ et xtensa-esp32s3-elf-size sur le PATH. Définir S3_LIBS vers la racine des bibliothèques S3 avec flags et qio_opi pour inclure la compilation GPIO cible. Lancer les deux .cir sous LTspice puis `python3 -B controle.py DOSSIER_RAW` avec les journaux fournis.
