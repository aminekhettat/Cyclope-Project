# H91 · Régler la force des sorties avant la première image

**Décision pour le banc.** Garder les rappels de 1,5 kΩ du candidat H85 sur le DOVDD commuté, sans rappel au 3,3 V. Commencer à 100 kHz avec une capacité de 75 pF ou moins et mesurer la durée basse de SCL. Conserver 4× comme témoin. Aucun réglage 1× à 4× n’est qualifié sur le module. La carte et le logiciel en service restent inchangés.

[Exigences](exigences.md) · [AMDEC](AMDEC.csv) · [Procédure de réception](reception.csv) · [Pilotage en C](force.h) · [Essais](essais.txt)

## 1. Emplacement de l’essai dans le pilote

La [table locale extraite](table.txt) est identique octet par octet à celle retrouvée dans l’ELF 16 Mio de H71. L’ordre concorde avec le [pilote public Espressif](https://github.com/espressif/esp32-camera/blob/master/sensors/ov3660.c) et sa [table de paramètres](https://github.com/espressif/esp32-camera/blob/master/sensors/private_include/ov3660_settings.h). L’ELF démontre la présence de la table. Vérifier son exécution sur le bus de la carte réelle.

|Indice à partir de zéro|Opération du profil initial|
|---:|---|
|0 et 1|Reset logiciel par 0x3008 = 0x82 puis attente de 10 ms|
|3|Veille logicielle par 0x3008 = 0x42|
|4 et 5|Directions 0x3017 et 0x3018 à 0xFF|
|6|Force par 0x302C = 0xC3|
|65|Sortie de veille par 0x3008 = 0x02|

Le [capteur, tableaux 2-5 et 7-1](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/OV3660_datasheet.pdf) affecte les bits 7 et 6 de 0x302C à la force des broches d’E/S. Tester aussi le retour SIOD. La réponse de son drain à ce réglage reste à établir. Pour les six bits bas égaux à 0x03, les codes sont respectivement 0x03, 0x43, 0x83 et 0xC3. Les documents donnent deux états initiaux différents pour le bit 0. Le banc refuse d’altérer ce bit si la lecture ne correspond pas au profil attendu. Aucune conversion de ces quatre codes en ohms n’est justifiée.

### Allocation CYCLOPE_GEN3_ESP32CAMSW

Le banc propose de remplacer uniquement le chargement de la table initiale OV3660 dans une construction d’essai du pilote. Un changement après esp_camera_init laisserait passer la première activation en 4×. Les écritures des directions précèdent celle de force dans la table. Mesurer aussi cette période de veille logicielle. Maintenir les conditions de démarrage H85, l’exclusivité du maître SCCB et le contrôle indépendant RESETB. Conserver les autres étapes du pilote.

* Le point d’entrée ov91_start reçoit la table originale et un accord explicite du banc. L’appelant doit valider le capteur et le profil, confirmer les rails, garantir des délais bornés dans chaque fonction du bus et fournir une inhibition indépendante du SCCB. L’hôte vérifie le SHA256 de la table avant les tests. La cible contrôle sa structure et les entrées critiques.
* Lire l’identité, revérifier la veille et lire deux fois la valeur avant écriture. Remplacer la force à l’indice 6, la relire immédiatement, à nouveau avant l’indice 65, puis après l’initialisation. En cas d’erreur de lecture, d’écriture ou de profil, demander l’inhibition matérielle. Un refus de paramètres avant démarrage laisse le matériel sous la responsabilité de l’appelant. Une panne après l’indice 65 peut laisser passer des signaux avant inhibition.
* Faire une initialisation complète par profil. Restaurer le témoin par un nouveau cycle en 4× uniquement après autorisation. Ne jamais relancer automatiquement après défaut. Conserver la force et l’état relevés dans le journal d’essai. L’activation de la capture doit encore être conditionnée par le pilote de la carte.

## 2. Retour SIOD en drain ouvert

LTspice 26.2.1, [120 premiers cas](resultats.csv) puis [120 cas complémentaires](detail-fin.csv). Ce sont des hypothèses de charge du drain du capteur. Deux conditions combinent 2,673 V avec rappel à +1 % et 2,884 V avec rappel à −1 %. Fuite de 1 µA vers la masse. Le drain de 25, 50, 100, 150 ou 250 Ω tire SIOD à zéro puis se libère. Les deux valeurs de rail n’incluent pas tous les états de défaut. En dessous de 2,7 V, le seuil système interdit déjà l’acquisition. Le cas à 2,673 V reste un essai de sensibilité.

Le [WROOM, caractéristiques DC](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) impose un haut de 0,75 VDD et un bas de 0,25 VDD. Les calculs utilisent 3,465 V au haut et 3,094 V au bas. Le tableau SCCB du capteur spécifie des fronts de 300 ns maximum à 400 kHz. Retenir la mesure entre 10 et 90 % du rail pour le tri, selon H85. Ce choix demande de distinguer niveau logique acceptable et franchissement du seuil de mesure.

**240 cas** satisfont les seuils statiques du WROOM. **140** satisfont aussi le tri des deux fronts. **64** ne franchissent pas les 10 % du rail et **36** ont un front trop long. Les cas non mesurables demandent une vérification des niveaux et des conventions de mesure. Le contrôleur recalcule les 240 instants de passage au seuil haut par l’équation RC avec une tolérance de 0,5 ns.

|Rappel à 75 pF|Montée maximale mesurable|Temps maximal de libération vers VIH|Courant statique bas maximal|Cas passant le tri|
|---|---:|---:|---:|---:|
|1 kΩ|167 ns|270 ns|2,84 mA|6/10|
|1,2 kΩ|200 ns|325 ns|2,38 mA|6/10|
|1,37 kΩ|229 ns|372 ns|2,09 mA|8/10|
|1,43 kΩ|239 ns|388 ns|2,00 mA|8/10|
|1,5 kΩ|250 ns|407 ns|1,91 mA|8/10|
|2,2 kΩ|367 ns|600 ns|1,31 mA|0/10|

[Synthèse initiale](bilan.csv) · [Synthèse complémentaire](bilan-fin.csv) · [Relevé des six références JLCPCB 0402](catalogue.csv)

Au minimum de 1,3 µs de phase basse et avec 0,9 µs de tAA, la colonne min_fenetre_ns retranche encore le temps RC. C’est une hypothèse volontairement pénalisante si tAA inclut déjà la transition. Le résultat de −7,45 ns avec 1,5 kΩ ne démontre pas à lui seul un échec à 400 kHz. Une durée basse réelle de 5 µs donnerait environ 3,69 µs dans le même calcul. À 100 kHz, vérifier la durée basse effective et maintenir l’objectif de fronts de H85. Essayer 1,37 kΩ en second si le point de mesure le justifie. Une résistance plus faible augmente le courant nécessaire pendant l’acquittement. Les deux autres rappels sur RESETB et PWDN ne sont pas modifiés par cet essai.

## 3. Preuves et limites

[Banc C11](essais.c) compilé avec contrôle des comportements indéfinis et exécuté sur la table locale de 199 entrées. Pour chaque profil, 197 écritures, neuf lectures et une attente. Le premier essai a montré qu’une incohérence sur les bits hauts de la première lecture pouvait passer inaperçue. Une seconde lecture est maintenant comparée avant écriture. Les quatre profils passent, ainsi que 1 944 injections de défaut et quatre refus de configuration. Les tests vérifient l’appel de la fonction d’inhibition, sans prouver son action physique. Compilation objet Xtensa S3 de 730 octets de texte hors fonctions externes. Aucun binaire chargé et aucune implantation proposée sur cette seule base.

Pour rejouer, placer les outils xtensa-esp32s3-elf sur le PATH et lancer `bash test.sh BIBLIOTHEQUE_CAMERA.a FIRMWARE.elf` avec les versions identifiées dans table.txt. Les fichiers constructeur ne sont pas redistribués. Générer les bancs par `python3 sccb.py` puis `python3 sccb.py fin`. Lancer les deux .cir sous LTspice au format RAW binaire standard puis exécuter `python3 mesures.py DOSSIER_RAW` et la même commande suivie de `fin`. Vérifier les exports par `python3 -B controle.py`.
