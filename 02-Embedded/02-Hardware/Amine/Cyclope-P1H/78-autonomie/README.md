# H78 · Deux heures à cinq images/s sous contrainte de 50 g

**Proposition pour essai.** Comparer le pack 102540 à la LP112442 et garder pour la maquette le PCB WROOM X5.5 de 1 mm à quatre couches, les parois existantes, le diffuseur compact H74 et les lames A77. La taille extérieure de 105,5 × 30 × 17 mm reste à arbitrer. Le point chaud à 35 °C peut limiter la transmission bien avant l’épuisement du pack. Aucun achat ni changement du circuit.

[Exigences](exigences.md) · [Blender](Pack102540.blend) · [Plafonds recommandés](contrat_parois.csv) · [Essais LTspice](mesures.csv) · [AMDEC](AMDEC.csv)

## 1. Comparer les packs à périmètre égal

|Piste|Donnée publiée|Inconnue critique|
|---|---|---|
|[LiPol LP112442](https://lipolbattery.com/LiPo-Battery-1000mAh%2B.html), témoin H35|1 250 mAh, 11 × 24 × 42 mm|Masse garantie et cotes finales avec protection|
|[BZ UFX 102540](https://www.bzbattery.com/hot-selling-communicator-lithium-battery-ufx-102540-1200mah-3-7v-li-po-batteries.html)|1 200 mAh nominaux, 10 × 25 × 42 mm, 21 g annoncés|Portée des 21 g, tolérances, courant et protection du produit livré|
|[THOR-102540](https://thorbattery.com/products/1200mah-lipo-battery/)|Cellule 10 ± 0,2 × 25 ± 0,5 × 40 ± 0,5 mm. Environ 42 mm après protection|Masse et longueur maximales, connecteur ACH et sonde personnalisés|

La recherche JLCPCB et LCSC sur 102540 ne fournit pas de preuve de pack équivalent à trois fils. Le code seul peut aussi désigner un contact à ressort. Garder les références externes en comparaison suivant l’exception batterie. Ne jamais associer le poids BZ aux tolérances THOR comme garantie. Exiger pour une même référence 1S, 1 200 mAh minimum à réception, protection intégrée au pack sans carte auxiliaire produit, sonde compatible H43, faisceau serti et détrompé JST ACH, polarité et courbes de décharge, vieillissement, charge, coupure et reprise. Les 1,053 A calculés à SYS au pic sous 3,20 V constituent un cas à reproduire avec le profil réel. Vérifier chute et seuil du protecteur, y compris à froid.

### Encombrement

Les [54 contrôles Blender](jeux.csv) reprennent la CAO A77. Début de protection à X 59,5, épaisseur longitudinale de 2 ou 3 mm, sonde et colle de 0,8 mm, réserve de 0,5 mm par face. Le scénario haut THOR à +15 % donne une épaisseur de 11,73 mm avant sonde. Les réserves résiduelles sont de 0,735 mm en épaisseur par côté, 0,75 en hauteur et 1 côté carte. Au talon, avec 3 mm de protection, les longueurs 103,5 / 104,5 / 105,5 laissent −1 / 0 / +1 mm. Avec 2 mm, ajouter 1 mm. La maquette sauvegardée montre le cas 105,5 mm, protection de 2 mm. Les coques raccourcies sont des coupes analytiques au talon. Les autres parois sont inchangées.

Pour la LP112442 à +15 %, la marge en épaisseur vaut 0,275 mm selon les hypothèses H77. Le gain de 0,46 mm par face du scénario THOR s’accompagne d’une réduction de marge en hauteur. Confirmer le faisceau, la vraie largeur du protecteur, la fixation antivibratoire et le gonflement admissible. Les jeux ne comprennent aucune qualification de la pression sur la poche.

### Masse finie

Les [cas exploratoires](masses.csv) conservent le câblage, les lames, les joints et l’interface thermique. La variante X5.5 initiale reste à 45,04 g nominal et 54,92 g maximum estimé hors incertitude. Une hypothèse de pack de 22 g nominal et 23 g maximum donne 43,04 g nominal et 50,92 g maximum. À postes inchangés, le plafond du pack est de 21,976 g hors faisceau. La réduction de capacité seule ne résout rien.

Deux répartitions, avec arrondis par excès de chaque poste et incertitude de pesée de 0,100 g, restent à faire garantir.

|Option|Somme des plafonds|Avec mesure|Marge|
|---|---:|---:|---:|
|[Coque plafonnée à 10 g](contrat.csv)|49,491 g|49,591 g|0,409 g|
|[Parois conservées](contrat_parois.csv)|49,401 g|49,501 g|0,499 g|

Privilégier la seconde. Conserver 11,435 g disponibles pour la coque et les plafonds H74 de 0,550 g de faisceau, 1,900 g de caméra, 7,900 g de PCBA et 0,600 g de maintien. La limite de 23 g hors fils inclut le protecteur et la sonde. Ni la prise mobile ni les deux lames ne sont oubliées. La plaque, son retour, la pâte et l’isolant disposent ensemble de 1,223 g. Ne pas amincir la coque pour solder une masse non mesurée. La [préconisation 3301PA de JLC3DP](https://jlc3dp.com/help/article/3301pa-nylon) dépasse 1 mm et cette filière demanderait une reprise des tolérances. Le [budget PCBA H75](../75-pcba/README.md) reste à prouver. Une fiche vide ne clôt pas M50. À réception, vérifier tous les justificatifs, puis peser le produit fini dans les deux orientations.

## 2. Débit réellement nécessaire

[Branche ESP32](../53-integration/branches.csv), révision locale 756007d. La route recadrée de esp32_s3_ai_camera_vv.ino décode en RGB565, recadre à 640 × 640, puis encode en JPEG 4:2:0 qualité 60. Le délai fixe de 200 ms après envoi, ligne 526, compromet cinq images/s. Vérifier la route effectivement utilisée et tester la [cadence H36](../36-autonomie/cadence.hpp). L’autre chemin peut transmettre le tampon caméra entier.

[Mesure des octets](images.csv) sur 24 objets distincts du dépôt Vision, dont des planches annotées. La simulation sur ordinateur adapte les scènes à 1 024 × 768 et reproduit le recadrage et la quantification des couleurs. L’encodeur Pillow et les scènes de test diffèrent du capteur et de la bibliothèque embarquée. Aucune valeur ne vaut distribution terrain.

- Étendue de 47 758 à 79 130 octets, médiane 62 452,5. À cinq images/s, **19 sur 24 dépassent 2 Mbit/s** avant en-têtes et reprises. Le [maximum physique BLE du S3](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf) ne garantit donc pas cette cible. Garder le BLE en étude pour les commandes, les défauts et la jauge. Conserver le Wi-Fi pour les images.
- Les 59 696 octets de result_initial demandent 2,388 Mbit/s en moyenne et **59,696 Mbit/s utiles pendant 8 ms**. Les [mesures TCP d’Espressif](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/wifi-driver/wifi-performance-and-power-save.html) distinguent environnement courant et enceinte blindée. Les scénarios à 40, 60 ou 80 Mbit/s restent des objectifs d’essai, sans garantie en HTTPS au porté.

## 3. Autonomie et thermique

Les [288 budgets](budget.csv) utilisent les phases H36 sur 200 ms, une pointe de 100 µs, 80 % de capacité utile, 120 à 400 mΩ de cellule, 70 mΩ de faisceau et 90 mΩ de chemin et PMIC. Le calcul conservateur divise la puissance par 3,20 V. Le minimum de tension à vide est 3,20 V plus la chute de pointe. L’interpolation de la courbe H36 donne la charge minimale à conserver. La charge disponible jusqu’à ce seuil divisée par deux heures donne le courant moyen autorisé. Le budget thermique impose la plus contraignante des trois surfaces et des deux interfaces de plaque au régime établi, avec frontière corps portée à 35 °C quand l’air est à 35 °C.

Pour 400 mΩ de cellule, 80 % de charge initiale, capture et traitement réunis en 15 ms, attente équivalente à 5 mA et air à 35 °C, la pointe impose de conserver 61,29 % de charge dans cette courbe. Le budget électrique d’émission est de 36,66 ms avec 1 200 mAh et 38,71 ms avec 1 250 mAh. À 60 % de charge initiale, la pointe échoue dès le départ. Ce sont des conditions d’essai, pas des seuils de jauge à programmer.

Au critère exploratoire de 37,35 °C, le point local limite les deux packs à **10,31 ms**, soit 25 769 octets à 20 Mbit/s, ou au moins 46,33 Mbit/s pour result_initial. Avec 20 mA d’attente, il ne reste que 1,93 ms. Une capture de 40 ms dépasse le budget à 35 °C. Le critère plus prudent de 35,56 °C interdit déjà le profil de référence à 35 °C. Aucune autorisation de port ne découle de ces températures de travail.

Les [32 simulations LTspice](mesures.csv) reprennent H74 avec 21 J/K pour le nœud cellule, corps à 34 °C, air de 25 ou 35 °C et interface ajustée ou interrompue par 0,35 mm d’air. Le calcul matriciel indépendant à 7 200 s retrouve les huit nœuds à moins de 0,00001 °C. Cet accord numérique ne réduit pas l’incertitude physique. À 35 °C et contact ajusté, pour 59 696 octets, les points locaux à 20 / 40 / 60 Mbit/s atteignent 38,62 / 37,38 / 36,97 °C. Le modèle suppose que le débit utile dicte la durée de puissance radio. Mesurer les appels de courant et la veille réelle, y compris les périodes de connexion, les pertes, le traitement JPEG et la sonde de cellule. Aucun essai humain avant validation thermique sur banc.

## 4. Réception et reproduction

- HW et CAO, branches CYCLOPE_GEN3_HW et CYCLOPE_GEN3_3D. Renseigner une copie de la fiche de masse. Mesurer l’assemblage avec pince, fils, protections, maintien et finitions. Confronter les dimensions maximales de lot au gabarit et aux essais A77.
- ESP32 et Android. Sur deux heures chronométrées, journaliser chaque image réellement reçue et dédupliquée selon [terrain.csv](terrain.csv). Utiliser une base de temps commune, origine au début du test. Synchroniser les extrêmes de tension et de température sur chaque intervalle, y compris les phases d’attente. Lancer `python3 terrain.py copie.csv 37.35 0.2` avec seuil d’étude et incertitude réellement justifiée en °C. Les indicateurs ne qualifient ni la température de cellule ni la durée maximale de fraîcheur, à contrôler séparément. Vérifier les pertes, les images périmées, l’autonomie réelle et la précision YOLO avant toute modification de qualité.
- Rejouer sur copie avec Python, NumPy et SciPy. Les données archivées suffisent à `python3 controle.py`, `python3 masse.py` et `python3 terrain.py`. Pour régénérer les données, utiliser `python3 images.py` avec Pillow et la révision Git locale, puis `python3 banc.py`. Exécuter portH78.cir et jpegH78.cir en batch sous LTspice 26.2.1. Pour la CAO, exécuter `blender -b ../77-acces/Acces.blend -t 2 --python-exit-code 1 -P cao.py`.
