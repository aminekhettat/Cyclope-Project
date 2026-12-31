# H06 · Diffuseur aluminium et isolation

**Le diffuseur soulage le blindage et concentre la chaleur au retour vers la coque.** À 35 °C, la limite de contact empêche encore de garantir deux heures. Pour le prochain essai, comparer sans plaque, plaque du plan et plaque courte. Ne figer ni le métal ni le chargeur sur ce seul calcul.

[Jeux](jeux.csv) · [Paramètres](plaques.csv) · [Usage porté](bilan_porte.csv) · [Détail](porte.csv) · [Charge seule](charge.csv) · [Budget](budget.csv) · [AMDEC et allocations](AMDEC.csv)

## 1. Intégration dans les originaux du 30 décembre

Le script [jeux.py](jeux.py) relit les enveloppes Blender exportées en H01 et contrôle les mêmes bornes dans les deux scènes. La plaque occupe X 18 à 50, Y −1,5 à −1 et Z −11 à 5 mm. Le retour rejoint le flanc Y −7 par une tranche de 0,5 × 16 mm. Le volume de 300 mm³ donne 0,810 g pour 2,7 g/cm³, hors fixation. Le flanc Y +7 côté pince est supposé côté peau. Confirmer sur les deux montages et vérifier toute surface accessible.

|Jeu entre enveloppes en mm|Plan 32 × 16|Court 25 × 13|
|---|---:|---:|
|Cellule nominale|4,00|8,00|
|Antenne, minimum 3D|3,91|5,90|
|Blindage ESP32|1,10|1,10|
|U1|2,30|2,30|

Le plan donne seulement 0,714 mm vers les volumes indicatifs BAT+, BAT− et TS. Le contact au flanc est géométriquement à zéro. La tranche nue de 8 mm² à travers 1 mm de polymère supposé à 0,2 W/(m·K) donnerait 625 K/W en conduction unidimensionnelle. L’hypothèse de 30 K/W exige une surface efficace d’environ 167 mm² à travers ce matériau, donc une liaison élargie ou un étalement démontré. La variante « libre » à 500 K/W documente un mauvais couplage. Les distances aux enveloppes ne démontrent ni la tenue mécanique ni la compatibilité RF. Le volume utile n’autorise pas à ajouter une épaisseur sans recontrôler le montage.

**Interface proposée pour essai.** Le jeu de 1,1 mm interdit de présumer un film mince au contact direct. Étudier une cale diélectrique calibrée de 1 mm et 0,1 mm total de pâte électriquement isolante, à ajuster aux tolérances et à la compression admissible. Géométrie courte à 0,535 g avec cale redécoupée, sans modifier la coque. Exiger résistivité, rigidité diélectrique, vieillissement, compatibilité avec le polymère, viscosité et étalement garantis. Une retenue captive à butées et un appui indépendant de la cellule reprennent les efforts. La pâte ne fixe rien. Arêtes adoucies, protection du faisceau et barrière isolante continue. À 50 g d’accélération hypothétique, effort inertiel du métal seul 0,397 N pour le plan, 0,263 N pour le court. Mesurer les résonances, le déplacement et l’isolement après vibration. Aucun clip qualifié ou ajouté aux originaux.

## 2. Conditions communes

Le [modèle](modele.py) reconstruit les [180 cas](../../Cyclope-P1G/105-chronometrage/couplage.csv) du lot 105, cinq profils, quatre capacités, trois résistances et trois courants de repos. Les 135 combinaisons à moins de 1 200 mAh sont des témoins. La grille « cible » reprend les 45 lignes de 1 200 mAh et ajoute 1 250, 1 400 et 1 600 mAh aux mêmes conditions. Les deux ensembles de 180 ont donc 45 lignes communes. Vérification automatique des 180 décisions électriques R, de l’énergie et de l’état de charge final. Le cas 24 impose de contrôler la dernière seconde.

Puissances d’acquisition et d’émission du lot 105, respectivement 0,740 et 1,184 W, repos selon profil. Charge utile répartie arbitrairement à 65 % dans le module et 35 % sur la carte. Pas de nouveau rendement appliqué aux puissances historiques déjà vues à la source. Résistance commune de 70 mΩ plus 50 mΩ pour R ou A et 15 mΩ pour B, ordres de grandeur issus des fiches [BQ24074](https://www.ti.com/lit/ds/symlink/bq24074.pdf), [AXP2101](https://datasheet.lcsc.com/datasheet/pdf/4f32bb3c83a61e426b4e09c536b24324.pdf) et [BQ25628](https://www.ti.com/lit/ds/symlink/bq25628.pdf). Valider le mode du BATFET et les courants de repos. L’hypothèse commune à R et A explique leurs résultats proches. Les pointes simultanées restent à examiner séparément.

Huit nœuds thermiques, air à 25 ou 35 °C, convection 8 ou 13 W/(m²·K), côté pince à 55 % de cette convection avec liaison de 65 K/W à un support à 34 °C uniquement au porté. Coque 100 × 29 × 16 mm. Capacités en J/K de 5 pour le PCB, 1,4 pour le blindage, 0,15 pour la jonction du chargeur, 6 pour la façade, 0,6 pour le point local, 7 pour le côté peau et 22 pour la cellule. Aluminium à 180 W/(m·K) et 0,9 J/(g·K). La résistance jonction-carte de 17,2, 10,8 ou 13 K/W respectivement sert à estimer Tj du chargeur. Le seuil de 125 °C est la borne de fonctionnement examinée, à distinguer du début de régulation thermique. Le blindage ne mesure pas Tj de l’ESP. Fixation, convection, chemin de retour et contact sont des hypothèses. Le modèle ne représente ni le gradient détaillé dans le métal ni l’environnement d’une tête réelle.

## 3. Porté pendant deux heures, charge interdite

Maxima en °C des 180 cas cible à 35 °C et h = 8. Les calculs gardent la charge électrique malgré un dépassement pour exposer le danger. Le seuil SYS historique de 3,116 V et 80 % de capacité utile servent à la comparaison électrique. Les résultats après épuisement d’un petit pack historique sont des extrapolations.

|Cas|Diffuseur|Tj chargeur|Blindage|Point extérieur|Coque peau|Cellule|
|---|---|---:|---:|---:|---:|---:|
|R|Absent|61,7|68,8|45,2|47,6|49,7|
|R|Plan|56,2|59,4|50,9|46,2|48,3|
|A|Plan|56,2|59,4|50,9|46,2|48,3|
|B|Absent|61,6|68,7|45,2|47,5|49,7|
|B|Plan|56,1|59,4|50,8|46,2|48,2|
|B|Court|56,3|59,9|51,0|46,1|48,0|

Sur la grille historique, 161 cas R et A, 163 B passent l’électricité. Sur la grille cible, les 180 cas passent l’électricité pour chaque architecture. Avec la plaque du plan et h = 8, 144 cas cible passent aussi sous 37,35 °C côté peau à 25 °C, seulement 24 à 35 °C. Au seuil bas de 35,56 °C, aucun à 35 °C. Ce sont les seuils de travail du [lot 105](../../Cyclope-P1G/105-chronometrage/README.md), sans valeur de certification. Une liaison plus conductrice vers le pack (« pont ») fait remonter la cellule R de 48,27 à 49,54 °C. La température admissible du pack exige la fiche de la cellule retenue. La marge au pire côté peau du plan R est négative de 8,84 °C.

Le [budget inverse](budget.py) impose une charge constante, 0,3 % de pertes chargeur et 2 % de pertes cellule en plus. À 35 °C et h = 8, la puissance utile pour atteindre 37,35 °C côté peau à deux heures passe de 175 à 196 mW avec la plaque. Au seuil bas, seulement 62 mW avec plaque. Mesurer la puissance moyenne au débit d’images requis avant de promettre la durée. L’augmentation de capacité seule ne résout pas la limite thermique.

## 4. Recharge autonome hors port

Palier thermique de deux heures à 5 V, batterie à vide de 3,3 ou 3,7 V, 120 ou 400 mΩ, 320 ou 500 mA imposés, ESP et caméra éteints. Cas de stress sans phase CV ni réduction automatique. La puissance en R et A vaut I × (5 − Vborne). Pour B, elle vaut Vborne × I × (1/η − 1) avec 80 ou 90 % supposés, toute la perte localisée dans le chargeur. La puissance de cellule vaut RI². Le palier ne vaut ni autorisation USB, ni confirmation de la capacité du chargeur à ce réglage, ni preuve de terminaison.

Avec plaque, ambiance 35 °C, h = 8, 3,3 V, 400 mΩ et 320 mA, Tj de R atteint 57,6 °C, A 54,4 °C et B 46,4 °C à 80 %. La cellule atteint respectivement 43,6, 43,6 et 40,1 °C. À 500 mA elle atteint 48,7 °C sur R et A, contre 44,0 °C sur B à 80 %. La variante B mérite la priorité pour mesurer la charge hors port. Le gain en fonctionnement porté est bien plus faible. Les colonnes peau hors port identifient la même paroi sans contact humain.

## 5. Vérification et essais

Exécuter avec NumPy et SciPy `python3 jeux.py`, `python3 etude.py`, `python3 budget.py`, puis `python3 recouper.py`. Lancer le fichier aluH06.cir dans LTspice 26.2.1 en mode batch et relire par `python3 recouper.py test`. Les 30 240 calculs portés et 1 024 paliers de charge sont des simulations numériques. L’écart maximal des maxima de groupe entre pas de 10 et 5 secondes vaut environ 0,0001 K. Les [12 cas LTspice](recoupement.csv) à puissance constante recoupent 96 températures finales à moins de 0,00001 K. Les deux solveurs partagent le même réseau. Cette concordance valide l’intégration numérique uniquement.

Instrumenter blindage, chargeur, prise, CTN de cellule, retour, flanc peau et face opposée par thermocouples fins et caméra IR à émissivité corrigée. Synchroniser tensions, courants et événements de coupure. Essayer à gauche et à droite sur support instrumenté, sans sujet humain. Comparer les trois géométries à 25 et 35 °C, orientation et convection maîtrisées. Répéter en charge hors port jusqu’à terminaison et reprise. Injecter sonde ouverte, en court-circuit, décollée et bloquée en valeur plausible, logiciel figé et retour USB. Vérifier la coupure indépendante et l’absence de reprise spontanée. Les seuils pack et peau, les tolérances des sondes, l’isolement après vieillissement, la tenue RF et les essais physiques restent ouverts.
