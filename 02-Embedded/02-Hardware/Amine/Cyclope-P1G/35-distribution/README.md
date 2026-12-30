# F3 · Réserver les retours de masse avant de distribuer les horloges

**Retenir la variante double comme point de départ pour les essais de commande de GPIO11.** Elle conserve les composants du [lot 34](../34-horloges/README.md). IN7 reste ouvert. 84 connexions manquent encore, dont VBUS, USB5, CMD2 et EANA. Ne pas commander cette carte ni y raccorder de capteur.

## Pourquoi réévaluer la permutation de R311 et R206

Dans le lot 34, le routage de toute la masse en une passe occupait les passages nécessaires à l’horloge et à AVDD. Il restait une longue dérivation vers R311. Ici on dessert d’abord trois points de masse côté B aux coordonnées en mm (87,10 et 73,30), (90,10 et 73,30) et (91,30 et 80,30). Le moteur peut alors raccorder MCLK_ESP et AVDD avant le reste des masses. Les deux tests utilisent cet ordre et les mêmes règles. La position des deux résistances est la seule différence d’implantation.

|Routage|Dérivation R311|U4.19 à U302.6|U203.5 à J2.4|Chute AVDD maximale|Connexions ouvertes|
|---|---:|---:|---:|---:|---:|
|Lot 34 court|20,89 mm|9,32 mm|33,62 mm|10,99 mV|83|
|[35 court](KiCad/court/Principal.kicad_pro)|8,17 mm|9,82 mm|16,08 mm|5,36 mV|85|
|[35 double](KiCad/double/Principal.kicad_pro)|3,66 mm|9,69 mm|16,08 mm|5,36 mV|84|

La permutation auparavant défavorable supprime ici un via sur la dérivation et rapproche le rappel de l’horloge. Les deux cartes passent ERC, contrôles géométriques DRC et parité. Dans les deux cas, KiCad retrouve la continuité de GND, V33, VIO, PRE, BAT, AVDD et des quatre réseaux d’horloge. Voir les [connexions restantes](reseaux.csv), [trajets](chemins.csv), [branches](branches.csv) et [vias](vias.csv). Un trajet continu ne garantit pas la qualité du retour de courant.

## Ce qui bloque encore IN7

Les [32 essais AVDD](analogique35.csv) et [128 essais des horloges](fronts35.csv) reprennent les hypothèses du lot 34, dont deux vias sur le chemin AVDD, sans nappe, diaphonie ni modèle des diodes du récepteur. Sur double le retard maximal simulé MCLK_ESP passe de 668 à 578 ps par rapport au lot 34 court. Le raccourcissement n’élimine pas les excursions. La [synthèse](synthese.csv) indique 3,826 V en pointe et −0,532 V au creux sur double.

L’entrée U302.6 est A5 sur le boîtier RJW. La [fiche TI SCES875C, sections 5.1 et 5.3](https://www.ti.com/lit/ds/symlink/sn74axc8t245.pdf) indique 0 à 3,6 V en fonctionnement recommandé et −0,5 à 4,2 V en limites absolues, avec condition de courant précisée en note 2. Le modèle sans écrêtage ne permet pas de vérifier ce courant. Ne pas en déduire une destruction ni une conformité.

Étape suivante proposée pour l’équipe embarquée — balayer la force de sortie de [GPIO11](../12-interface/affectation.csv) sur un banc isolé, avec lecture de retour via les [API ESP-IDF](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/gpio.html). Les 18 et 42 Ω simulés représentent des hypothèses de source, sans correspondance démontrée avec les codes logiciels. Observer les passages de seuil, les fronts et le courant avant tout choix. Conserver IN7 ouvert jusqu’aux essais de mire prescrits.

## Reproduction

Avec les dépendances des lots 30 à 34, lancer `bash rejouer.sh /tmp/test35c court` et `bash rejouer.sh /tmp/test35d double` dans deux destinations neuves. Dans le moteur, IVPCMAG donne l’ordre VIO, V33, CPCLK, CMCLK, MCLK_ESP, AVDD, GND. Le masque 7 réserve les trois points décrits ci-dessus. Les fichiers .txt conservent les ajouts de cuivre. Les compteurs internes de recherche ne tiennent pas compte de la totalité des zones. Utiliser les rapports KiCad après remplissage.

Sur les deux projets archivés, lancer `python3 mesurer.py` puis `python3 modeles.py`. Simuler analogique35.cir et fronts35.cir en batch sous LTspice 26.2.1, puis lancer `python3 simulations.py`. Vérifier les extrêmes indépendamment pour chaque réseau.
