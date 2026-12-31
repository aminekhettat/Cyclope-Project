# F3, F6 et F9 · Bus image et vias remplis

**La variante c8 devient le support de recherche pour libérer les passages.** Le passage à huit couches ne permet toujours pas une acquisition complète. Aucune commande de fabrication. En particulier, STOP, OE_N, USB5, VBUS et BAT_SCL restent ouverts sur c8. Le lot 35 reste la comparaison sans via dans les plages.

|Carte partielle|Couches|Vias totaux|Dont en plage|Connexions ouvertes|Bits complets entre J2 et U4|
|---|---:|---:|---:|---:|---|
|[c6](KiCad/c6/Principal.kicad_pro)|6|225|30|61|Y3 et Y5|
|[c8](KiCad/c8/Principal.kicad_pro)|8|242|43|46|Y5 et Y9|

## Géométrie et coût

Conserver la position des composants du [lot 35 double](../35-distribution/README.md), les horloges, la paire USB et le cuivre de GND, V33, VIO, BAT et AVDD de départ. Le remplissage final des plans tient compte des nouveaux trous. Les nouveaux vias ont un diamètre de 0,30 mm et un trou de 0,15 mm, les anciens restent à 0,40 et 0,20 mm. La couronne nominale des petits vias vaut 0,075 mm. Les minima KiCad associés sont ajustés explicitement dans poser.py, avec une isolation trou-cuivre de 0,20 mm et une séparation trou-trou de 0,25 mm. Pistes de signal et intervalle nominal de 0,10 mm. Les rapports ERC, géométrie DRC et parité passent sur les deux cartes. La [liste des liaisons manquantes](reseaux.csv) empêche leur validation.

Sur c8, de haut en bas, les couches internes sont GND, signaux, V33, VIO et BAT avec signaux hors zones réservées, signaux, GND. Sur c6, retirer les deux couches internes dédiées aux signaux. Les pistes de données peuvent donc emprunter des couches adjacentes aux masses. Contrôler chaque transition et les chemins de retour après routage. La carte reste sur l’enveloppe nominale de 1 mm. Le [guide d’épaisseur JLCPCB](https://jlcpcb.com/blog/standard-pcb-thickness) décrit cette plage en huit couches. Le détail diélectrique doit être confirmé dans le configurateur avant calcul d’impédance et mise à jour CAO.

**Exiger des vias remplis et recouverts de cuivre dans les plages** et faire confirmer le procédé [POFV de JLCPCB](https://jlcpcb.com/news/free-via-in-pad-6-20-layer-pcbs-pofv), les options de perçage, la finition et le devis complet. Les [capacités publiées](https://jlcpcb.com/capabilities/pcb-capabilities/) indiquent un surcoût pour les perçages de 0,15 mm. Aucun coût final déduit du service annoncé pour le remplissage.

Le [contrôle des perçages](vias.csv) utilise les polygones de cuivre des plages sur les deux faces. Il vérifie qu’un trou en plage est sur le même réseau et calcule la distance nominale entre périmètre du trou et bord de plage. Le recentrage de TP4 sur c8 augmente cette distance de 0,074 à 0,145 mm. Le minimum global vaut 0,088 mm sur c6 et 0,095 mm sur c8. La tolérance de position annoncée de ±0,075 mm laisse peu de réserve avant les autres dispersions. Cette mesure géométrique ne garantit ni la qualité du remplissage ni la planéité. IN8 reste ouvert, gravité proposée 8 pour la perte de fonction, occurrence 4 sans retour de série et détection 7 car un défaut caché peut échapper à la seule inspection visuelle.

## Simulation de la réception des données

Le [contrat des 16 signaux](interfaces.csv) vérifie séparément les deux côtés des traducteurs. La [sélection pour LTspice](bits.csv) ne retient que les bits reliés sur leurs deux réseaux. Les longueurs équivalentes ajoutent 1 mm par via sur la carte. Pour les [108 cas](donnees37.csv), reprendre le banc du lot 12 avec 6 ps/mm de délai additionnel. Balayer 10, 20 et 40 MHz, trois couples de délais des traducteurs et 10, 25 ou 50 pF. Hypothèses de basculement des données au front descendant et de lecture au front montant. Le seuil des données est fixé à 2,475 V et celui de l’horloge à 1,65 V.

|Bit|Intervalle minimal avant lecture|Intervalle minimal après lecture|
|---|---:|---:|
|c6 Y3|6,649 ns|7,154 ns|
|c6 Y5|6,639 ns|7,164 ns|
|c8 Y5|6,631 ns|7,172 ns|
|c8 Y9|6,571 ns|7,232 ns|

Ces intervalles ne sont pas des marges garanties. Il manque la nappe, la gigue, les limites réelles de sortie du module et les contraintes de capture de l’ESP32-S3. Vérifier également l’intégrité des alimentations après les nouvelles perforations. Ne pas extrapoler aux six bits absents.

## Reproduction

Reprendre les dépendances des lots 30 à 36. Lancer `bash rejouer.sh /tmp/test37c6 6 3` puis `bash rejouer.sh /tmp/test37c8 8 3` dans deux destinations neuves. Le dernier argument impose un ordre décroissant pour les deux groupes de données. Le script centrer.py cible le routage c8 de cette révision. Les fichiers c6.txt et c8.txt conservent les segments obtenus. Sur les cartes archivées, lancer successivement `python3 controle.py`, `python3 mesurer.py`, `python3 modele.py`, simuler donnees37.cir sous LTspice 26.2.1 en batch puis lancer `python3 essais.py`.
