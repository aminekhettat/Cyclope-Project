# H92 · Horloges réelles de la liaison OV3660–WROOM

**Ne pas passer la seule consigne logicielle à 24 MHz.** Le pilote étudié tronque 160/24 à 6. XCLK atteindrait 26,67 MHz. Conserver le profil actuel de 20 MHz comme témoin. Pour obtenir 24 MHz en JPEG XGA, tester la source 240 MHz divisée par 10 avec le multiplicateur OV3660 à 25 et le diviseur PCLK à 10. Ce profil garde la cadence interne et la cadence vidéo calculées du témoin. Il ne demande aucun composant supplémentaire.

[Exigences](exigences.md) · [Profils](profils.csv) · [Audit du pilote](audit.txt) · [Simulation](fronts.csv) · [AMDEC](AMDEC.csv) · [Essais C](essais.txt)

## 1. Chaîne d’horloge du S3

La branche CYCLOPE_GEN3_ESP32CAMSW au commit 756007d demande 20 MHz en JPEG XGA. Le câblage cible reste celui de [H85](../85-ov3660/interface.csv), XCLK sur GPIO11 et PCLK sur GPIO8. Le programme existant utilise encore les GPIO5 et 15 pour ces fonctions. Aucun essai sous tension avec le mauvais profil.

La [couche S3 d’Espressif](https://github.com/espressif/esp32-camera/blob/master/target/esp32s3/ll_cam.c) met les champs fractionnaires à zéro et divise 160 MHz par la consigne entière dans ll_cam_config et xclk_timer_conf. Le contrôle de la bibliothèque locale retrouve le dividende, la division entière et la sélection 3 dans les deux fonctions. Le [manuel S3, chapitre 29, figure 29.3-3](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf) et le [HAL S3](https://github.com/espressif/esp-idf/blob/master/components/esp_hal_cam/esp32s3/include/hal/cam_ll.h) donnent la source PLL_F160M pour 3 et PLL_D2 pour 2. Le commentaire du pilote sur la source 3 est incohérent avec le manuel.

Le [banc S3](xclk_s3.c) exige la fréquence source attendue, le contrôleur à l’arrêt et la confirmation de la fermeture de la porte. Pour le profil 24 MHz, sélectionner PLL_D2 uniquement si le système rapporte 240 MHz. Vérifier la stabilité de la source, la gestion d’énergie et l’accès exclusif au périphérique. Les entrées booléennes du banc représentent des conditions à établir par l’intégrateur. Relire le registre ne prouve pas la fréquence physique. Appliquer le profil lors de la configuration initiale et empêcher tout changement dynamique ramenant la division générique.

## 2. PLL et retour vidéo

La [fiche OV3660, figure 2-7 et tableaux 2-7 et 2-8](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/OV3660_datasheet.pdf) donne le prédiviseur, le multiplicateur et le diviseur du retour. Dans les cas étudiés, prédivision par trois, diviseur racine à un, diviseurs système et SELD5 à un. PLL = XCLK × multiplicateur / 3. SYS = PLL / 4. En division manuelle PCLK = PLL / (2 × pdiv). Les limites de tri incluent REFIN de 4 à 13,5 MHz, VCO entre 150 et 500 MHz et la limite de 216 MHz figurant dans le dessin. Confirmer les réglages exacts auprès du fournisseur. Le [WROOM](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) limite la réception DVP à 40 MHz.

|Profil JPEG XGA|XCLK MHz|Mult.|pdiv|PLL MHz|SYS MHz|PCLK MHz|
|---|---:|---:|---:|---:|---:|---:|
|Témoin actuel|20|30|10|200|50|10|
|Demande 24 avec pilote inchangé|26,667|30|10|266,667|66,667|13,333|
|Correction de XCLK seule|24|30|10|240|60|12|
|Candidat à cadence conservée|24|25|10|200|50|10|
|Candidat compatible avec le banc 12 MHz|24|24|8|192|48|12|
|Branche existante à 16 MHz|16|24|8|128|32|8|

Les colonnes ne garantissent pas le nombre d’images par seconde. Le recadrage, les temps de trame et le JPEG restent à mesurer. La branche 16 MHz est sous la borne de VCO de la figure. Les profils dont la PLL dépasse 216 MHz sont écartés à ce stade. Le témoin à 20 MHz conserve de l’intérêt si le gain du 24 MHz n’est pas établi.

**Point critique au démarrage.** La [table H91](../91-force/table.txt) réveille la caméra à l’indice 65. L’analyse du tableau binaire n’y trouve aucune écriture des six registres de cadence avant cette étape. Si le retour automatique est déjà actif avec un facteur de réduction horizontale inférieur à deux et les valeurs de reset, la formule permet 90 MHz à XCLK 20 MHz et 108 MHz à XCLK 24 MHz. Ce sont des cas limites calculés. La présence d’impulsions et le rapport de réduction pendant l’initialisation sont inconnus. Mesurer dès la sortie de veille, même lorsque le contrôleur de capture est arrêté.

## 3. Application au pilote

Le [pilote commun](https://github.com/espressif/esp32-camera/blob/master/driver/esp_camera.c) effectue le reset du capteur avant le réglage de taille. Le [pilote OV3660](https://github.com/espressif/esp32-camera/blob/master/sensors/ov3660.c) reprogramme la PLL dans set_framesize. En JPEG XGA avec une consigne autre que 16 MHz, il demande 30 et 10. Cela écraserait le profil à 24 MHz.

Le [banc de configuration](cible.h) prolonge H91 en contrôlant les registres 0x3824, 0x460C, 0x303D, 0x303C, 0x303B et 0x303A avant l’écriture de réveil. Il préserve les bits hors masque. La racine reste à zéro dans le registre. La fiche désigne le bit 2 et le code public place la commande au bit 6. Ne pas utiliser une division racine différente sans clarification.

* Dans la construction de banc seulement, conserver RESETB actif et RUN bas pendant le réglage S3, puis suivre les délais H85. Vérifier physiquement XCLK avant accès SCCB. Gérer les deux chemins de configuration initiale et de changement de fréquence.
* Appeler init92 au chargement du tableau initial avec une autorisation explicite. Pour le seul mode JPEG XGA vérifié, remplacer la reprogrammation générique de PLL de set_framesize par confirmer92. Refaire la vérification après set_pixformat et toute reconfiguration. Inhiber sur erreur sans relance automatique.
* Les sources sont compilées séparément. Aucune intégration ni programmation du produit. Le [pilote SCCB natif](https://github.com/espressif/esp32-camera/blob/master/driver/sccb-ng.c) demande les rappels internes et le pilote commun peut piloter RESETB et PWDN en sortie classique. Résoudre ce conflit avec H85 avant branchement. Le chemin de secours doit être indépendant du SCCB.

## 4. LTspice et contrôles

[45 traces](fronts.csv) issues de cinq motifs, trois charges et trois résistances. Chaque trace contient dix impulsions. Source H85 après la porte, 0 à 2,8 V en 1 ns, résistance de 25 Ω, ligne de 55 Ω et retard de 226 ps. Le modèle ne simule ni la puce S3 ni la gigue intrinsèque de la porte.

À 24 MHz avec 22 Ω, montées de 1,06, 1,63 et 3,06 ns pour 8, 15 et 30 pF. Avec 47 Ω et 30 pF la montée atteint 5,07 ns. Conserver 22 Ω pour la première mesure. Sans résistance à 8 pF, excursion simulée de −0,499 à 3,299 V. Le cas fractionnaire hypothétique alterne sept, sept et six cycles à 160 MHz. La moyenne donne 24 MHz, mais les périodes varient de 37,50 à 43,75 ns. Le motif illustre le risque sans prédire le synthétiseur réel. La division entière évite ce mécanisme. Les résidus pic à pic inférieurs à 0,003 ns sur le modèle entier sont numériques. Vérifier la limite de gigue de 1 ns à 24 MHz et les fronts aux deux extrémités.

Les douze combinaisons de trois profils et quatre forces passent le banc hôte. Les 2 964 défauts simulés déclenchent la protection attendue. Deux profils incohérents sont refusés. Le test rétablit aussi volontairement la paire 30 et 10 et détecte la perte des deux profils 24 MHz. Les essais logiciels ne prouvent pas le verrouillage de la PLL ni la tenue de l’inhibition matérielle.

## 5. Reproduction

Avec le même environnement que H91, définir S3_LIBS vers la racine esp32s3-libs 4.0.0 et ajouter les outils Xtensa au PATH. Exécuter `python3 audit.py BIBLIOTHEQUE_CAMERA.a FIRMWARE.elf` avec le fichier .map voisin puis `bash test.sh BIBLIOTHEQUE_CAMERA.a FIRMWARE.elf`. Exécuter `python3 horloge.py`, lancer clkH92.cir sous LTspice 26.2.1 au format RAW binaire standard puis `python3 mesures.py DOSSIER_RAW` et `python3 -B controle.py`.
