# Réception de la capture GEN3

## Préparer le témoin

CYCLOPE_GEN3_ESP32CAMSW, révision examinée 756007d9e6e87e9ba475547e8f61445663f08558, dossier ESP32Cam_Cyclope_III/esp32_s3_ai_camera_vv. Les lignes 89–93 sélectionnent un tampon. Les lignes 175–192 et 220–239 écrivent sur le réseau après obtention de l’image, avant de rendre le tampon. Les lignes 539–552 initialisent la caméra avant le Wi-Fi. Le délai de 200 ms du flux ne commande pas l’alimentation radio.

Le [guide Espressif](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/wifi-driver/wifi-performance-and-power-save.html) décrit les réveils de la station aux intervalles d’écoute. La [fiche WROOM, tableau 6-4](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) indique une pointe de 355 mA en émission 802.11b à 20,5 dBm dans ses conditions d’essai. On ne peut pas obtenir le courant sans radio en soustrayant ce nombre à un budget global théorique.

Ne brancher le module qu’après vérification du brochage H85, du mode H93, des protections H60, des rails et du profil d’horloge H92. Travailler d’abord sur charge contrôlée. N’activer aucune modification de l’alimentation de l’AXP sans confirmation des conditions autorisées de polarisation.

## Plan de mesure à réaliser

1. Rejouer sur charge les deux échelons 65 → 400 et 65 → 858 mA, montée et descente de 5 µs, palier de 100 µs. Déclencher aussi sur la descente. Enregistrer simultanément courant et 3,3 V au WROOM, SYS, ALDOIN, DOVDD entre J2.11 et J2.15, AVDD entre J2.4 et J2.2 et cœur entre J2.10 et J2.15. Si les canaux manquent, répéter sur charge déterministe avec une référence temporelle commune. Conserver les acquisitions avant et après retour au repos.
2. Sur témoin autorisé, enregistrer une capture locale à radio non initialisée avant WiFi.begin, puis répéter après association, avec trafic entrant, émission et retransmissions. Comparer à l’envoi différé de l’image en mémoire. Conserver B1 et le traitement local des défauts prioritaires. Tracer nombre d’images, corruptions, durée de capture, latence, pertes réseau et énergie par image. Ne pas couper la connectivité de l’utilisateur comme solution par défaut.
3. Vérifier D0…D7, HREF, VSYNC et PCLK par rapport à la masse du WROOM. Mesurer la marge haute Vligne − 0,75 V33 pendant les hauts valides et la marge basse 0,25 V33 − Vligne pendant les bas valides. Vérifier séparément les passages de seuil aux fronts utiles selon H85. Corriger le décalage temporel des sondes. Déduire bruit et incertitude de mesure. Une réserve de 50 mV est une cible exploratoire.
4. Répéter aux limites de tension, température, capacité effective et impédance de nappe. Refuser toute sortie de plage des rails ou violation des niveaux et temps requis. Tester l’arrêt en pleine émission, le retour de tension et la perte d’un seul rail selon H60, H87 et H93. Ne jamais valider sur la moyenne des onze voies.

## Consignation

Rattacher au rapport le numéro de carte, la version du module et de la nappe, la révision du firmware, les réglages PLL, la force de sortie, les sondes, les conditions, les traces brutes et l’écart minimal par signal. Les mesures sur cible restent à réaliser.
