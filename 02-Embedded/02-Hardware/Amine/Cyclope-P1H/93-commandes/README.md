# H93 · Empêcher les rappels internes du S3 de réalimenter l’OV3660

**Décision de maquette.** Conserver les quatre résistances de 1,5 kΩ vers DOVDD commuté à 2,8 V, sous les conditions de [H85](../85-ov3660/README.md). Réserver I²C1 au capteur, à 100 kHz. Aucune pièce supplémentaire pour cet essai. La protection hors tension reste ouverte.

[Exigences](exigences.md) · [Adaptateur S3](commandes.c) · [AMDEC](AMDEC.csv) · [Banc hôte](essais.c) · [Résultats](essais.txt)

## Défaut constaté et correction proposée

Le [pilote SCCB Espressif](https://github.com/espressif/esp32-camera/blob/master/driver/sccb-ng.c) active les rappels internes lors de la création du bus. Dans la bibliothèque S3 4.0.0, SCCB_Init écrit 1 à la position 60 de la pile avant i2c_new_master_bus. La structure commence à 32 et la compilation confirme le décalage 28 des indicateurs. Le [pilote caméra](https://github.com/espressif/esp32-camera/blob/master/driver/esp_camera.c) pilote aussi RESETB et PWDN en sortie classique si on lui donne des broches positives. Le logiciel 756007d les laisse déjà à −1. Conserver cette exclusion et corriger le brochage selon H85.

|Signal|GPIO|Responsable sur CYCLOPE_GEN3_ESP32CAMSW|
|---|---|---|
|RESETB|12|Séquenceur, maintient le zéro pendant la préparation|
|PWDN|13|Séquenceur, libère la ligne au repos|
|SDA|14|Bus I²C1 préconfiguré, rappel interne désactivé|
|SCL|21|Même bus, rappel interne désactivé|

1. Avant la montée des rails, assurer la sécurité électrique des broches dès le reset matériel. Le logiciel ne couvre pas la ROM. Fermer la porte XCLK et vérifier les autorisations H60 avant ouverture du bus. Réserver les quatre GPIO et le port sans concurrence avec l’AXP. Initialiser etat93 à zéro.
2. Appeler ouvrir93. Activer le drain ouvert avant de précharger les niveaux. Contrôler le multiplexage, le routage de sortie, les rappels et le mode de chaque GPIO. Suivre les temps de H60, abaisser PWDN avant de libérer RESETB. Vérifier les tensions physiques à J2.
3. Utiliser config93 uniquement avec le profil [H92](../92-horloges/README.md) intégré et contrôlé. Les deux broches SCCB à −1 demandent SCCB_Use_Port. Vérifier controle93 avant et après esp_camera_init et esp_camera_deinit. Le booléen de profil est une précondition fournie par le superviseur. Ce banc ne modifie ni le pilote existant ni sa table de registres.
4. Suivre le [repos vidéo H90](../90-repos/README.md), puis réaffirmer RESETB avant de libérer PWDN. Conserver le bus entre les prises. Le [code ESP-IDF](https://github.com/espressif/esp-idf/blob/master/components/esp_driver_i2c/i2c_common.c) peut retirer le drain ouvert avant de couper la sortie. Réserver fermer93 au banc avec capteur physiquement isolé et pilote retiré. Un DOVDD nul ne suffit pas.
5. Pour tout refus, le superviseur doit inhiber le flux et exécuter le traitement de défaut H60 sans relance automatique. Une erreur partielle peut laisser une sortie dans son état précédent. L’adaptateur seul ne garantit pas la coupure.

## Retour dans DOVDD initialement à zéro

[LTspice 26.2.1](odH93.cir) · [Journal](odH93.log) · [18 cas](retours.csv) · [Vérification analytique](controle.py)

Maximum à 9,999 ms, en volts. Chaque colonne représente un scénario indépendant. Le rail comporte 1 µF et une décharge hypothétique. Ces résistances de décharge servent au calcul et ne sont pas ajoutées à la BOM.

|Décharge|Deux rappels internes|Quatre rappels internes|Une sortie haute|Fuite totale 4 µA|
|---:|---:|---:|---:|---:|
|150 Ω|0,033|0,065|0,309|0,0006|
|1 kΩ|0,207|0,390|1,370|0,004|
|100 kΩ|1,558|2,396|3,408|0,038|

Le S3 est modélisé à 3,094 ou 3,465 V. Chaque rappel interne supposé de 30, 45 ou 90 kΩ est en série avec 1,5 kΩ. Pour la sortie haute, remplacer le rappel interne par 30 Ω. Pour n voies identiques, la source équivalente vaut Rs = (Rint + 1 500 Ω) / n. La tension finale vaut V33 × Rb / (Rs + Rb) et la constante de temps vaut (Rb en parallèle avec Rs) × 1 µF. Même avec seulement 4 µA, 100 kΩ donneraient 0,40 V en régime établi. Le modèle de conflit indépendant 30 Ω contre 15 Ω donne 1,155 V et 77 mA au maximum. Aucun courant admissible ne se déduit de ce calcul.

Les 90 mesures concordent avec les solutions analytiques à moins de 0,1 µV. Cette précision ne vaut que pour les circuits linéaires étudiés. Les diodes internes, les charges du module, la coupure des LDO, les fuites réelles et la température peuvent changer les résultats. Aucune tension du tableau ne garantit la conformité du capteur.

## Validation avant routage

Depuis ce dossier, lancer python3 -B controle.py et bash test.sh avec les outils Xtensa dans PATH et S3_LIBS pointant sur esp32s3-libs/4.0.0. Le script compile le code cible puis exerce une copie avec périphériques simulés sur hôte. Deux profils acceptés, 74 défaillances d’appel, 32 altérations et quatre états de sortie active refusés. Les tests ne reproduisent ni le comportement temporel ESP-IDF ni la matrice d’entrée matérielle.

Sur prototype instrumenté, enregistrer DOVDD, V33, RESETB, PWDN, SDA, SCL et XCLK depuis la mise sous tension. Répéter à froid, en veille, pendant un reset, sur défaut de bus et lors de la disparition de chaque rail. Vérifier la libération réelle des lignes, la lecture de l’identifiant, les niveaux et les injections aux extrêmes. Examiner les pointes pendant le changement de fonction des GPIO. Rejeter le profil en présence d’une alimentation parasite ou d’un dépassement des limites constructeur. La marge DVP négative de H85 reste une condition de blocage indépendante.
