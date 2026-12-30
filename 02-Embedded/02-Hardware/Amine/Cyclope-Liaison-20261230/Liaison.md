# Cyclope GEN 3 — liaison batterie et caméra, 30 décembre 2026

Étude documentaire et calculs à partir de Cyclope-GEN3-Architecture-20261230/Architecture.md, fonctions F1 à F5. Aucun essai physique. Les critères ci-dessous sont proposés pour une maquette hors port.

## Choix pour la maquette

Conserver la recharge USB-C 5 V sur la batterie, avec joint de façade, contrôle CC1 et CC2, deux Rd indépendantes de 5,1 kΩ, protection d’entrée et inhibition de charge en présence d’humidité. Le courant de charge dépend de l’annonce de la source et du bilan thermique.

Pour éviter toute confusion tactile, proposer un câble souple captif côté caméra, avec sortie surmoulée et soulagement de traction. Une seule jonction détachable côté batterie réduit les résistances et les entrées d'eau. D'abord utiliser une embase à détrompage mécanique et pilote séquencé au banc. Pour le port, privilégier un décrochage magnétique après mesure de l'effort transmis au visage.

Prévoir cinq fonctions au minimum, masse, VSYS protégé, SDA, SCL et présence. Réserver des contacts supplémentaires pour IRQ ou PG si nécessaires. Masse en premier, pilote en dernier et premier à s'ouvrir. À défaut de séquence garantie, revoir la détection et prouver la sécurité en accostage oblique. Maintenir la puissance coupée tant que la présence, la sécheresse et la température ne sont pas validées. Prévoir coupure autonome au départ, blocage du courant inverse, protection contre inversion de polarité, surtension et rampe à l’arrivée. Vérifier séparément ces fonctions.

## Magnétique

Rosenberger MultiMag 6 limité à 1 A, insuffisant. MultiMag 15 annoncé à 4,5 A maximum, 12 V, 10 000 cycles minimum et environ 14 N de décrochage moyen. Demander le courant par broche, la résistance après vieillissement, le plan de contacts et la tenue à l’eau dans chaque état. Le fabricant ne garantit pas sur la page consultée le fonctionnement retourné à 180°. La force moyenne ne suffit pas pour autoriser le port.

Option sur mesure à neuf plots alignés, avec mêmes fonctions de part et d'autre du centre. Ordre proposé GND, VSYS, SDA, SCL, pilote, SCL, SDA, VSYS, GND. La symétrie conserve les signaux après rotation de 180°. Imposer un centrage mécanique avant contact et un pilote en retrait. Vérifier chaque contact de puissance au courant complet en cas de contact jumelé ouvert. Tester les décalages d’un pas et les débris métalliques avant toute alimentation réelle. Cette proposition n’est pas le brochage MultiMag.

## Dimensionnement et vérification

Pour deux fils cuivre AWG 24 de 30 cm, la boucle à 20 °C vaut 50,5 mΩ. Sur les 110,5 mΩ alloués, garder 60 mΩ au maximum pour contacts et terminaisons cumulés. À 1,45 A cela donne 160 mV de chute et 232 mW dissipés au total. Viser 55 mΩ maximum sur le retour. Mesurer en quatre fils après flexions, sueur et vieillissement. Refaire le bilan à chaud et ajouter séparément les pertes des protections. Vérifier la tenue au seuil haut de limitation de 1,80 A et durant la coupure.

Réserver le câble au bus de gestion. Conserver la commande capteur locale. Placer l’adaptation 1,8 vers 3,3 V près de l’AXP2101, sous réserve de confirmer ses niveaux. Exiger haute impédance hors alimentation des deux côtés et activation seulement si les deux rails sont valides. Démarrer à 100 kHz avec rappels de 2,2 kΩ par domaine et 200 pF maximum visés par segment. Vérifier à l’oscilloscope les montées sous 1 µs, les niveaux bas pendant émission radio et l’absence de réalimentation. Le modèle précédent ne laissait que 42 mV sur le niveau bas supposé côté AXP.

Tester sur alimentation limitée les deux orientations, approche de biais, retrait en charge, rebonds, court-circuit et fuite résistive. Exiger absence de permutation ou d’alimentation avant validation, coupure sur défaut, VIN au plus 5,5 V en fonctionnement. Contrôler corrosion et échauffement sous sueur artificielle. Viser IP67 du boîtier complet branché et débranché, préciser si bouchon requis. Essayer séparément les projections et la sueur. Aucun indice IP acquis.

## Variante tout USB-C

Un vrai port source côté batterie demande conversion VSYS vers 5 V régulés, gestion CC et limitation adaptée. Côté caméra prévoir entrée USB-C réceptrice. Recalculer le courant batterie à basse tension et la marge de surtension. Ne pas exposer VSYS brut sur VBUS ni affecter D+ et D− à SDA et SCL. Les fils SBU ne sont pas garantis sur un câble USB 2.0 et un mode alternatif exigerait négociation et gestion d’orientation.

Solution standard envisageable avec microcontrôleur hôte USB dans la batterie, maître I²C local de l’AXP2101, et caméra périphérique USB si son processeur le permet. Échanger des commandes de gestion par USB avec temporisation et état sûr à la déconnexion. Vérifier le sens des commandes, la disponibilité USB et la consommation de veille avant sélection.

## Documents consultés

- [M5StickC Plus](https://docs.m5stack.com/en/core/m5stickc_plus) et [schéma](https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/669/k016-p-StickC-Plus-sche.pdf), copie Stick.pdf. USB vers CH552T, AXP192, Grove séparé sur G32 et G33 avec 5 V et masse. Modèle supposé d'après la dictée.
- [ESP32-CAM V1.6](https://raw.githubusercontent.com/SeeedDocument/forum_doc/master/reg/ESP32_CAM_V1.6.pdf), copie Seeed.pdf. GPIO26 et 27 pour la commande locale du capteur, alimentation 5 V vers AMS1117. Ce schéma ne valide pas une liaison externe.
- [Rosenberger MultiMag](https://www.rosenberger.com/product/multimag/)
- [USB-IF Type-C](https://www.usb.org/usb-type-cr-cable-and-connector-specification)
- [Espressif USB Host sur ESP32-S3](https://docs.espressif.com/projects/esp-usb/en/latest/esp32s3/usb_host.html), exemple de plateforme hôte uniquement.
