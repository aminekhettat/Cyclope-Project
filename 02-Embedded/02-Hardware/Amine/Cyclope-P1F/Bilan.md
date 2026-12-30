# Cyclope P1F – essai de commande du démarrage

Décision de conserver P1E en l’état. Le banc couvre la commande EN, sans modèle interne X-Powers ni simulation du processeur. Il ne valide pas le démarrage du système.

## Sources et réglages persistants

La fiche X-Powers v1.4 livrée par LCSC pour C3036461 est identique octet pour octet à celle de XPowersLib. Ce sont deux copies du même document.
- https://www.lcsc.com/product-detail/C3036461.html
- https://datasheet.lcsc.com/datasheet/pdf/4f32bb3c83a61e426b4e09c536b24324.pdf
- https://raw.githubusercontent.com/lewisxhe/XPowersLib/master/datasheet/AXP2101_Datasheet_V1.4_en.pdf
- https://www.ti.com/lit/ds/symlink/tps63802.pdf

Sections 6.5, 6.6 et 6.13. Une eFuse est un élément de configuration non volatile programmable électriquement une seule fois. La colonne EFUSE désigne un réglage permanent dont la valeur est chargée au type de reset indiqué. La fiche décrit les réglages personnalisables et ne publie ni procédure de programmation usine ni profil garanti pour le code de distribution. La lecture I2C montre le registre courant. Une écriture normale ne reprogramme pas les fusibles. Les niveaux de séquence vont de 0 à 6, le code 7 exclut une sortie du démarrage. Le démarrage rapide 0x2B bit 7 est désactivé au reset d’alimentation. Les réglages de réveil dépendent de 0x26.

Registres 0x80 bits 4 à 0 et 0x90 bits 3 à 0 au reset système, consignes 0x92 à 0x95. Le registre 0x23 active par défaut les coupures pour sous-tension des convertisseurs. Le registre 0x25 règle le délai de PWROK de 8 à 64 ms après stabilisation et prévoit par défaut un contrôle après 128 ms. La broche 29 est bidirectionnelle. La fiche indique un niveau bas initial puis une remontée. La topologie électrique, le courant absorbable et l’état permanent hors marche doivent être confirmés avant de relier une résistance à VRTC.

## Essais LTspice

Sim/Essai.cir utilise une commande hypothétique à drain ouvert, 47 kΩ vers VRTC, 100 pF et 1,2 µA de fuite totale supposée. Les valeurs 1,71 et 3,465 V explorent les extrêmes RTC avec 5 % de marge. VSYS est imposé à 2,6 ou 4,7 V, sans modèle de coupure. Seuils garantis EN de 0,4 et 1,2 V. Les deux références idéales ancien et direct correspondent à ALDO4 éteint et à EN reliée à VSYS maintenue. Les essais ne prédisent ni la probabilité des défauts ni la tension réelle de VSYS.

Cas 1 à 4, délais de 8 à 64 ms. Cas 7, fuite de 5 µA. Cas 8, résistance de conduction de 5 kΩ au lieu de 500 Ω. Ces 24 essais respectent les seuils dans les fenêtres mesurées, bas maximal 0,328 V et haut minimal 1,475 V. Cas 5, défaut imposé de validation des sorties, aucun démarrage initial. Cas 6, sortie supposée haute impédance après extinction, EN reste actif. Ces huit contre-exemples testent des hypothèses et ne démontrent pas un défaut du silicium. La reprise est commandée séparément. Relancer dans Sim avec LTspice -b Essai.cir puis python3 analyse.py.

## Conditions pour une nouvelle carte

Obtenir le profil garanti pour la référence et le lot, les règles de câblage des convertisseurs inutilisés et la spécification de PWROK à l’arrêt. P1E laisse FB1 à FB4, LX1 à LX4 et SW ouverts. Un convertisseur activé sans sa boucle peut empêcher PWROK. La dixième erreur ERC concerne GPIO1. Aucune exclusion ajoutée.

Sur banc d’évaluation équipé des inductances et isolé de la caméra, capturer avant toute écriture 0x23 à 0x27, 0x80, 0x90 à 0x95. Observer VSYS, VRTC, PWROK, ALDO4, EN, V33 et reset ESP en démarrage batterie, USB, double alimentation et arrêt prolongé. Vérifier les tensions caméra avant raccordement. Une lecture sur un échantillon ne garantit pas les lots futurs.
