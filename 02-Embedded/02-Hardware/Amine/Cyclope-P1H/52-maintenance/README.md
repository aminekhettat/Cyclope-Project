# H52 · Journal de terrain et mise à jour

## Écart avec le logiciel existant

Le fichier esp32_s3_ai_camera_vv.ino de la branche CYCLOPE_GEN3_ESP32CAMSW au commit 756007d utilise esp_camera, WiFi et WebServer. Sur ce fichier, VSYNC et HREF utilisent GPIO1 et 2, XCLK utilise 5, SDA et SCL utilisent 8 et 9, RESET et PWDN sont déclarés absents. Flasher cette configuration telle quelle sur la cible H51 créerait des conflits. Les mesures ADC1 et la commande de la caméra doivent être arbitrées avant un essai du firmware sur carte. Ce dossier ne modifie aucune branche logicielle.

## Partitionnement de travail

Pour le module N16R8 de H37, [proposition sur 16 Mio](partitions.csv) avec deux applications de 6 Mio, données OTA de 8 Kio, NVS de 20 Kio et deux zones spécifiques. Reste 3 579 904 octets en fin de mémoire. La taille du chargeur d’amorçage sécurisé, les clés NVS, l’image réellement signée et les espaces de maintenance doivent encore être vérifiés. Ne pas flasher cette table sur un produit existant. Une migration incorrecte écraserait les paramètres ou le firmware.

Vérification de conversion avec [gen_esp32part.py v5.4.2](https://github.com/espressif/esp-idf/blob/v5.4.2/components/partition_table/gen_esp32part.py), SHA256 bb711aa9e03a2fb8cd1ae2bc6c2abb8c5536b5dd553a0fecf01cf4cc03bbd617. Conversion avec --flash-size 16MB puis [relecture binaire](retour.csv). La version de l’outil sert à cette vérification, sans imposer une version de production.

## Défauts et interruptions d’écriture

Lancer python3 essais.py. [Bilan](bilan.txt). Enregistrements de 128 octets dont 120 utiles, CRC sur 4 octets et marque finale sur 4 octets. La marque est écrite après le contenu. La dernière page effacée peut être incomplète. Chaque file comporte un secteur de rotation de 4 Kio en plus de la capacité promise. Les 4 096 et 128 événements restent lisibles avant validation du suivant lors des trois tours du modèle. Par file, le banc balaie 33 limites d’effacement par entrée et 129 coupures par octet. Il rejette 1 024 altérations unitaires. Les effacements physiques ne suivent pas nécessairement cet ordre. Il faut tester le vrai composant, l’écriture chiffrée par blocs et les pertes d’alimentation. Le CRC vérifie l’intégrité accidentelle uniquement.

Exemple de dimensionnement, à un événement persistant par minute, la file ordinaire garde 68 h 16 min. À dix par minute, elle garde environ 6 h 50 min. La file critique indépendante évite qu’un défaut de liaison répétitif chasse un défaut batterie. Mesurer les taux après agrégation avant de fixer une durée. Garder les événements détaillés en RAM et persister les transitions importantes. Tester la reconstruction d’une séquence commune sur les deux files et l’accusé de réception après perte réseau.

## OTA et repli

[256 cas](ota.csv) décrivent l’image à viser selon signature, compatibilité, énergie, version, autotest et étape d’interruption. Le résultat est une règle de décision, pas une exécution du chargeur. En particulier, une coupure après sélection peut provoquer un premier essai de B au retour de l’alimentation. Exiger une politique de récupération explicite avant validation. Programmer le repli ESP-IDF, vérifier le premier démarrage hors ligne en mode silencieux, l’image précédemment valide, les limites de version et la migration réversible. L’absence de téléphone ne doit jamais provoquer une boucle de rollback. Ne pas activer de fusible durant ces essais. Références [partitions](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/partition-tables.html) et [OTA](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/system/ota.html).
