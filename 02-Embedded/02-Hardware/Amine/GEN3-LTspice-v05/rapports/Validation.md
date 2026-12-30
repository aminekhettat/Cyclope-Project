# Marges, autonomie et plan d’essai

## Décision de conception

Autoriser une maquette instrumentée sur alimentation de laboratoire limitée. La mise en fabrication et les essais portés restent prématurés. Les valeurs sont des simulations et des hypothèses de dimensionnement.

Le banc Marges reprend Prototype avec des conditions plus défavorables. Le cas 1 est nominal. Les cas 2 et 3 combinent une cellule à 180 mΩ, un BATFET à 120 mΩ, des contacts à 150 mΩ, des capacités utiles divisées par deux, une réponse de 20 µs et une consigne de 3,22 ou 3,40 V. Le pas maximal vaut 100 ns avec une capacité numérique de 1 pF à chaque nœud. Les trois cas nominaux recoupent Prototype à mieux que 1 mV sur le minimum de sortie.

- À 3 V, les cas dégradés échouent. VSYS descend à 2,463 et 2,454 V. Ces valeurs franchissent VOFF de 2,6 V et sortent du domaine du TPS2553 de 2,5 V minimum. Le 3,3 V calculé ensuite n’a aucune valeur de qualification. Le modèle ne coupe pas automatiquement l’AXP2101. Les durées de filtrage et les seuils configurés sont à vérifier.
- À 3,2 V, le pire cas ne garde que 80 mV de marge sur VOFF. Le courant de ligne monte à 1,683 A en crête, dans la zone de dispersion du seuil du TPS2553. La sortie FAULT peut être temporisée. Son état haut pendant un pulse court ne prouve pas l’absence de limitation.
- À 3,7 V, le maximum de sortie dégradé atteint 3,536 V pour 3,6 V maximum sur l’ESP. Réduire les tolérances du pont si les mesures confirment un risque de dépassement. Mesurer aussi le démarrage sans charge.
- Prévoir une réduction des émissions et de la cadence caméra avant batterie faible. Caractériser d’abord la résistance interne de plusieurs packs et la chute dans la connectique. Ne pas abaisser VOFF pour masquer le problème.

## Autonomie conditionnelle

Autonomie.csv extrapole trois plateaux du banc Prototype à 3,7 V. La capacité utile supposée est de 80 ou 90 % de la capacité nominale. Le calcul divise la capacité utile par le courant cellule mesuré dans le modèle sur un plateau court. Il n’intègre pas de décharge réelle. Les colonnes ibase, cellule et ibat_tx des bancs complets concernent respectivement les paliers de 398, 910 et 453 mA à la sortie. Dans les bancs à démarrage différé, le premier palier rx correspond à la radio seule.

Avec une cellule hypothétique de 1 200 mAh et le palier de 398 mA maintenu, le courant batterie simulé est de 443 mA, soit 2,17 à 2,44 h. Pour 4 h, prévoir dans cette hypothèse 1 968 à 2 214 mAh ou viser 240 à 270 mA de moyenne batterie avec 1 200 mAh. Au palier de 453 mA, l’estimation tombe à 1,85 à 2,08 h. La masse, les dimensions, le vieillissement et le courant admissible du pack sont décisifs. Les temps de fonctionnement ne peuvent pas être promis sans mesure à cinq puis dix images par seconde sur le logiciel cible.

## Charge et échauffement

Charge simule une insertion et un retrait de 5 V à batterie 3,7 V. Les limites de 100, 500, 900 et 1 500 mA sont imposées. Aucune négociation USB ni validation de l’autorisation côté source. Courant cellule positif en décharge. À 500 mA disponibles, la batterie se recharge légèrement au palier de 398 mA mais fournit encore 508 mA pendant la pointe. À 1,5 A autorisé, le chargeur idéal tire 1,367 A au pic en chargeant la batterie à 400 mA.

Thermique.csv estime la perte instantanée du trajet linéaire par le produit du courant USB et de la différence entre 5 V et VSYS estimé. La chute batterie et BATFET est approchée par 155 mΩ fois le courant cellule. Le pic atteint environ 1,69 W dans le trajet linéaire auquel s’ajoute la perte du BATFET. Aucun modèle thermique de carte ou de boîtier n’est appliqué. Suspendre les essais portés en charge jusqu’à validation thermique. Contrôler TS, le profil de charge du pack, les limites d’entrée et le comportement de la protection autonome.

## Recette proposée

1. Équipe électronique. Tester sans cellule avec un émulateur limité en courant. Relever simultanément BAT, VSYS, VIN, 3,3 V, PG, courant et défaut. Balayer les quatre tensions et les fronts de charge. Critères initiaux de 3 à 3,6 V après établissement et aucun dépassement de 3,6 V au démarrage. Contrôler VSYS au-dessus du seuil configuré, la tension du TPS2553 et l’absence de redémarrage.
2. Équipe électronique. Mesurer à quatre fils la boucle, extraire l’inductance sur un front connu, relever les capacités sous polarisation. Vérifier les transitoires par sondes adaptées puis répéter après flexion et cycles d’insertion. Débrancher chaque extrémité avec et sans alimentation. Aucune entrée au-delà de sa valeur absolue. Revoir la protection si VIN dépasse 5,5 V en fonctionnement.
3. Équipe embarquée. Vérifier OTP et registres de démarrage AXP2101, désactivation des rails inutiles, TS, niveau IO, séquence PWRON et arrêts USB présent ou absent. Interdire tout retour de courant par les lignes quand un boîtier est hors tension. Contrôler le bus réel aux deux extrémités, montée inférieure à 1 µs en mode standard.
4. Caméra. Obtenir le plan du flex et l’ordre des alimentations. Valider chaque niveau logique avant raccordement au module. Mesurer les deux courants avec horloge et compression aux cadences visées. Remplacer les sources synthétiques par des fichiers PWL horodatés.
5. Intégration. Mesurer les températures en charge et en diffusion dans le boîtier fermé. Vérifier le profil de décharge, la jauge et les seuils avec un pack qualifié. Mesurer deux heures minimum et quatre heures cibles. Documenter les courants de repos, pertes de liaison et le volume disponible avant choix du pack.
