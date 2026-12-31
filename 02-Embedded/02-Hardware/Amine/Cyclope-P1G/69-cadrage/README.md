# F2, F3, F4 et F5 · Recadrage sur ESP32-S3 et coût d’une cadence réelle

**Retenir pour banc logiciel le recadrage avec un seul tampon et l’attente résiduelle.** Aucun changement de composant. La température reste bloquante à 35 °C. Ne pas flasher le produit. Le démarrage et la boucle de la compilation d’essai sont inhibés. Aucun fonctionnement en charge ou en port humain n’est validé.

## Origine de l’écart de cadence

Dans la [révision logicielle auditée](https://github.com/aminekhettat/Cyclope-Project/blob/756007d9e6e87e9ba475547e8f61445663f08558/02-Embedded/01-Software/ESP32Cam_Cyclope_III/esp32_s3_ai_camera_vv/esp32_s3_ai_camera_vv.ino#L457-L530), le flux HTTPS recadre une entrée JPEG XGA puis attend 200 ms **après** le transfert. Avec 40 ms de capture et traitement et 8 ms de transmission, le cycle vaut 248 ms, soit 4,03 images/s. Le [correctif d’essai](compiler.py) attend uniquement les 152 ms restantes. En cas de dépassement il ne crée aucune dette de temps. Le temps de capture comprend toute attente de tampon. Le délai système, la contention et la réception Android peuvent encore réduire le débit. Le flux HTTP distinct continue à servir du XGA et doit être exclu de cet essai.

## Mémoire et fidélité

Le [code C++](cadre.h) conserve le carré central de 640 × 640 pixels à partir de (192, 64), sans interpolation. Il déplace les lignes de bas en haut pour ne jamais écraser une ligne encore à lire. La destination est décalée de 687 744 octets sur la première ligne et de 196 992 sur la dernière. La première moitié de l’allocation sert ensuite à la sortie JPEG, la seconde aux pixels RGB565. Qualité 60 et sous-échantillonnage 4:2:0 inchangés.

|Tampons explicites|Avant|Essai|
|---|---:|---:|
|Pic simultané en octets|2 392 064|1 638 400|
|Plus grande allocation en octets|1 572 864|1 638 400|
|Allocations par image hors codec|3|1|

Gain au pic de 753 664 octets. L’allocation contiguë augmente de 65 536 octets et reste occupée jusqu’à la fin de l’envoi. Mesurer la fragmentation en PSRAM. Les tampons caméra, le codec et TLS sont hors bilan. Le [test hôte](test.cpp) sous ASan et UBSan compare chaque octet de 32 images synthétiques, refuse quatre paramètres invalides et contrôle 6 006 cas temporels, y compris le rebouclage du compteur. Aucun gain de courant ou de temps processeur n’est déduit du gain mémoire.

## Ce que montre LTspice

[Modèle](cadence69.cir) · [Journal](cadence69.log) · [216 cas](mesures.csv) · [Contrôle indépendant des moyennes](bilan.py)

Le réseau thermique reprend la coque sans écran du lot 68 avec support 20 K/W et échange 8 W/(m²·K). Le courant moyen détermine la puissance fournie. Pour les pertes de cellule, on pondère les **carrés** des courants par les durées. Le modèle moyenne les phases sur chaque période, sans simuler les transitoires d’alimentation. La température est calculée sans arrêt pour mettre en évidence les situations où le seuil serait franchi.

|À 35 °C avec transfert de 8 ms|Attente en mA|Images/s|Courant moyen en mA|Pic avant en °C|
|---|---:|---:|---:|---:|
|40 ms et délai fixe|60|4,03|90,97|42,26|
|40 ms et délai résiduel|60|5|98,40|42,85|
|40 ms et délai résiduel|5|5|56,60|39,51|
|15 ms et délai résiduel|5|5|32,23|37,57|
|15 ms et délai résiduel|5|10|59,45|39,73|

Les modes 0, 1 et 2 représentent respectivement le logiciel actuel, la correction à 5 Hz et une cible exploratoire de 10 Hz. Les 200 mA actifs et 320 mA en émission viennent des hypothèses du lot 15. Les durées et les courants de repos sont balayés indépendamment. Aucune commande de veille n’a été ajoutée. Même le scénario 15 ms et 5 mA, très optimiste, reste 0,22 °C au-dessus des 37,35 °C nominaux. Cette différence est inférieure aux incertitudes du modèle. Sur 36 cas du mode 1 par ambiance, 33 atteignent 5 Hz, dont 20 restent sous ce seuil à 25 °C et aucun à 35 °C. La capacité théorique suppose 80 % disponibles et deux heures sans interruption.

## Reproduire et décider

1. Lancer LTspice sur cadence69.cir puis bash verifier.sh. Le script réutilise la section de contrôle des interfaces du lot 64. Les [16 signaux](interfaces.csv) de Reserve sont vérifiés de U4 à J2. [ERC](Reserve-erc.rpt) et [DRC](Reserve-drc.rpt) sans anomalie, aucune liaison ouverte, parité vérifiée.
2. Depuis le dépôt Git avec la révision ESP32 disponible, lancer python3 compiler.py sous Arduino CLI avec esp32:esp32 4.0.0 et les dépendances du projet. Les sources temporaires sont supprimées. [Compilation](compilation.txt) avec deux avertissements hérités, HTTP_ANY et commentaire multiligne. Il reste 41 384 octets dans la partition applicative sélectionnée. Vérifier la table de partitions avant intégration.
3. Sur banc séparé, vérifier l’activation de OE_N et SCCB_EN avant d’intégrer la caméra. Le correctif ne pilote pas encore U401. Comparer les temps d’acquisition, décodage, recadrage, encodage et envoi avec les mêmes scènes. Mesurer sur deux heures le courant pack, la mémoire libre contiguë minimale, les pertes et l’âge des images au téléphone. Dater l’acquisition et la réception avec horloges recalées. Vérifier séparément la réaction du verrou sur mannequin. Aucun risque clôturé.
