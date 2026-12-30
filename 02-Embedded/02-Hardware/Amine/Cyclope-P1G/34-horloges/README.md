# F3 · Horloges, résistances de rappel et alimentation analogique

**Retenir la position de R312 du projet court pour poursuivre l’étude.** Conserver R311 à sa place pour l’instant. Les trois cartes rétablissent la continuité d’AVDD, CMCLK, MCLK_ESP, PCLK et CPCLK, tout en conservant V33, GND et VIO reliés. La nouvelle priorité repousse d’autres connexions, notamment PRE, USB5 et VBUS. **Aucune carte n’est prête pour fabrication ou mise sous tension.**

## Trois implantations sous KiCad 9.0.8

|Carte|Réglage|Branche R312|Branche R311|U203.5 vers J2.4|Connexions ouvertes|
|---|---|---:|---:|---:|---:|
|[initial](KiCad/initial/Principal.kicad_pro)|Placement reserve du lot 33, priorité revue|8,48 mm|20,61 mm|37,17 mm|81|
|[court](KiCad/court/Principal.kicad_pro)|R312 sur B.Cu près de U302 et CPCLK avant CMCLK|0 mm|20,89 mm|33,62 mm|83|
|[double](KiCad/double/Principal.kicad_pro)|Comme court avec permutation des positions R311 et R206|0 mm|23,39 mm|33,62 mm|85|

Les trois cartes passent ERC, géométrie DRC et parité. Les rapports DRC détaillent les liaisons manquantes. La [liste des réseaux](reseaux.csv) compte toutes les ramifications. Les [chemins](chemins.csv) distinguent les extrémités. Par exemple, les 35,39 mm de cuivre AVDD du projet court incluent TP15 et C206. Seuls 33,62 mm séparent le régulateur du connecteur.

### Lire une dérivation

Pour un arbre à trois extrémités S (source), C (charge) et R (rappel), la longueur propre de la dérivation vaut (SR + CR − SC) / 2. Le [tableau des branches](branches.csv) applique cette relation aux distances entre centres de raccordement sur grille. Sur court, la piste passe directement par la plage de R312. Le trajet utile CMCLK s’allonge de 7,25 à 7,55 mm et la branche séparée disparaît. Pour les deux réseaux sans rappel, la longueur et le nombre de vias sont répartis à parts égales dans le modèle. Les demi-vias du tableau représentent cette convention.

### Essais LTspice 26.2.1

- [Alimentation analogique](analogique34.csv). 48 cas combinent trois cartes, 28 ou 56 mA, 20 ou 70 °C cuivre, 25 ou 35 µm externes, facteur de section 0,8 ou 1. Hypothèses du lot 11 pour la source à 2,772 V avec 0,15 Ω et 1,1 µF effectif. La chute résistive maximale entre régulateur et nappe descend de 12,13 à 10,99 mV. Le câblage reste très long. Mesurer aussi bruit et retour de courant sur la carte, en présence des commutations du convertisseur.
- [Horloges](fronts34.csv). 192 cas couvrent trois cartes, quatre réseaux, deux vitesses de front (0,5 et 2 ns), deux charges (4 et 12 pF), deux impédances (40 et 60 Ω) et deux résistances de source (18 et 42 Ω). La ligne idéale prend 6 ps/mm et 1 mm équivalent par via. Rappel de 10 kΩ avec charge parasite supposée de 0,4 pF. Le modèle isole la ligne auxiliaire lorsqu’une branche est absente. La [synthèse](synthese.csv) donne les extrêmes indépendants et le retard entre premiers passages à mi-tension. Les sources sont idéales, sans diodes de limitation, diaphonie, nappe ni modèle IBIS. Les résultats servent à comparer les géométries. Ils ne démontrent ni les limites absolues ni la marge de capture des données.
- Pour chaque carte, mesurer ensuite au récepteur et à la source avec une sonde à faible capacité. Vérifier les fronts multiples, le dépassement, les temps de maintien et de préparation avec les données DVP. La version double allonge la branche de R311 et laisse une connexion EANA supplémentaire ouverte. Écarter cette permutation.

## Reproduction

Utiliser les dépendances des lots 30 à 33. Pour chaque nom initial, court ou double, lancer par exemple `bash rejouer.sh /tmp/test34court court` dans une destination neuve. Le script reprend le placement du lot 33 et importe les deux plans de puissance avant routage. Comparer les résultats au DRC des fichiers archivés. Lancer `python3 mesurer.py` puis `python3 modeles.py` dans ce dossier. Simuler analogique34.cir et fronts34.cir en batch, puis lancer `python3 simulations.py`. Les fichiers .txt conservent les segments proposés. Aucune modification du schéma ni des références d’achat.

## Risque IN7 · À vérifier avant branchement du capteur

Sur court, le retard maximal simulé de CMCLK diminue de 587 à 540 ps. En revanche MCLK_ESP atteint 3,816 V en pointe et −0,520 V au creux dans le modèle sans écrêtage. Ce signal arrive sur U302.6, côté 3,3 V. Ces valeurs ne sont pas des mesures sur le capteur. Elles motivent l’ouverture de [IN7](../20-reception/AMDEC.csv) et la comparaison d’une suppression de la longue dérivation avec un amortissement à la source. Cotation provisoire de gravité 8 pour la perte possible du flux, occurrence 4 faute de statistiques terrain et détection 7 car un ERC propre laisse passer le défaut. Confronter les mesures aux limites garanties des deux récepteurs et contrôler les trames avec une mire et la radio active pendant deux heures.
