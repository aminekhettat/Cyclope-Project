# F2, F4, F5 et F6 · Contact thermique et logement de la cellule

**Écarter le pont seul.** Il refroidit l’électronique au prix d’un point chaud sur une surface qui peut faire face à la tempe. Garder la maquette pour essais sur mannequin. Aucun des trois cas ne satisfait le filtre interne de 42 °C à 100 mA dans toutes les conditions. Ce filtre du lot 15 n’est pas une limite de sécurité.

## Où passe la chaleur ?

Dans [Blender](Cyclope-Jeux.blend), la face du diffuseur à Y = −3,4 mm se trouve à 4,4 mm du couvercle intérieur. Pour 24 × 13 mm, la résistance L/(λ A) de l’air immobile vaut 542 K/W en conduction seule. Celle du pont hypothétique à 3 W/(m·K) vaut 4,70 K/W. Le lot 15 regroupait tout le chemin carte vers surface dans 4 K/W. Ici ces 4 K/W ne représentent que la liaison carte vers diffuseur. Le pont est masqué par défaut.

Maxima à deux heures pour 35 °C ambiants et 250 mA continus, en °C. Chaque colonne prend le maximum sur huit combinaisons de convection, obstruction et appuis.

|Variante LTspice|Carte|Surface la plus chaude|Cellule|
|---|---:|---:|---:|
|0 · air et paroi ordinaire|81,50|54,90|54,86|
|1 · pont seul|72,33|63,81|52,15|
|2 · pont et paroi diffusante|62,95|57,19|49,56|

[Modèle](coque57.cir) · [288 cas](mesures.csv) · [Journal](coque57.log). Un ampère représente un watt, un volt un degré Celsius. La puissance de 3,7 I est répartie entre cellule (0,22 I²) et carte. La paroi de 1,2 mm passe de 0,2 à 3 W/(m·K) en variante 2. La diffusion latérale supposée passe de 40 à 2,67 K/W. Les appuis équivalents valent 20 ou 80 K/W. Les fractions exposées et h de 8 ou 13 W/(m²·K) sont repris du lot 15. Le point local est déduit de la surface avant pour éviter le double comptage. Le calcul stationnaire indépendant par bilan des flux retrouve les cinq températures à 0,019 °C près. Cela vérifie les équations. Les conductances réelles, les transitoires radio, la charge USB, le rayonnement et le contact cutané restent à caractériser.

## Correction d’encombrement

L’isolant empiétait de 2,8 mm sur le volume factice de 44 × 9 × 22 mm. Réserver 0,25 mm sur la cloison laisse 0,25 mm libre en longueur. Une accumulation défavorable de 0,30 mm donnerait déjà 0,05 mm d’interférence. Conserver les réserves latérales du lot 22 et demander les cotes maximales du pack protégé avec fils et gonflement. Vérifier la tenue diélectrique du film et son adhérence. Aucun effort de fermeture ne doit s’appuyer sur la poche.

Le [contrôle Blender](contacts.csv) compare les projections des boîtes et les intersections des facettes pour les deux pièces modifiées. Une valeur négative indique un jeu. Le corps creux englobe les pièces sans croisement de faces. Les deux positions du clip sont incluses. Ces vérifications nominales ne démontrent ni la tenue mécanique ni l’étanchéité.

## Reproduire et décider

Exécuter coque57.cir dans LTspice puis bash verifier.sh avec KiCad 9, Blender 5 et Python avec NumPy et pcbnew. Les cartes 55, 24 et 21 Limite communes aux trois variantes donnent zéro erreur ERC, DRC, parité et connexion ouverte. Les 157 enveloppes réextraites sont identiques au lot 54. Aucun changement de nomenclature.

M1, MC1 et IN2 restent ouverts. Sur mannequin instrumenté, injecter la puissance mesurée à 5 puis 10 images/s, relever le blindage, la paroi sous le pont, la tempe simulée et la poche pendant deux heures des deux côtés. Tester séparément la charge à l’arrêt. Mesurer les jeux et refaire les essais après vibrations et contrôle des joints. Avant tout port humain, définir les critères de contact et de coupure et vérifier la panne du capteur.
