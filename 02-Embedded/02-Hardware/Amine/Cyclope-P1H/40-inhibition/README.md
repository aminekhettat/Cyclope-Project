# H40 · Empêcher une commande parasite sur EN

**Décision de revue.** Rejeter le transistor de dérivation. Le superviseur TPS3839G25 reste un témoin de laboratoire. Il filtre les impulsions courtes dans le modèle choisi, mais les marges dépendent du pilote et des fuites. Il ajoute quatre poses. Il ne justifie ni le retrait du verrou ni le lancement du routage.

[Schéma à seuil](seuil/Verrou.pdf) · [Schéma à dérivation](shunt/Verrou.pdf) · [Budget](budget.csv) · [AMDEC](AMDEC.csv) · [Résultats KiCad](kicad.txt) · [Contrat F7](../39-arret/README.md)

## 1. Dérivation par le signal d’inhibition

R89 vient de SAFE. Le BSS806N Q401 tire EN à la masse quand INH est haut. Les trois couples R89/R85 sont 160/137, 39/100 et 100/160 kΩ. Les [384 essais](shunt.csv) incluent des rampes de 100 µs et 10 ms, un contact représenté par une inhibition persistante, un défaut de grille et un condensateur C81 déjà chargé. Les valeurs sont des contraintes injectées. Le modèle MOS de H24 ne simule ni les diodes de protection des entrées logiques ni la capacité variable avec la tension.

Même avec une grille saine, si C81 est préchargé et SAFE en haute impédance, la remontée par R83 donne jusqu’à 2,83 V sur EN. Le rail SYS du circuit réel pourrait écrêter cette tension en absorbant le courant parasite. Avec une inhibition en panne, le départ à la libération de SAFE reste possible même après stabilisation. La variante KiCad illustre le premier couple, qui tombe aussi à 1,079 V en marche.

## 2. Validation temporelle de PILOTE

PILOTE reste la conjonction de DEM et MEM du [noyau H27](../27-logique/README.md). Il alimente U401 par R401 de 1 kΩ avec C401 de 100 nF. RESET de U401 rejoint EN par R89 et R85 de 160 kΩ chacun. C402 de 3,3 nF réduit le couplage capacitif de VBUS. Le chemin de KILL conserve R11 sur PILOTE. La commande utilisateur, l’inhibition caméra et la gestion du bouton coincé restent celles de H32 et H39. Aucune sortie programmable de l’AXP ne commande EN.

Le [TPS3839G25DBZR](https://www.ti.com/lit/ds/symlink/tps3839.pdf) a un seuil descendant entre 2,267 et 2,360 V et une hystérésis typique de 23 mV. Délai de libération compris entre 120 et 350 ms. Le RESET est déclaré valide dès 0,6 V à 1 µA, avec VOL chiffré à partir de 0,9 V. GND, RESET et VDD sont respectivement les broches 1, 2 et 3 en DBZ. [C702201](https://jlcpcb.com/partdetail/C702201) comptait 204 pièces au relevé. C702205, seuil 2,63 V, laisse moins de marge en marche. La version compacte C702206 était épuisée. Le TPS3831K33 C544470 alimenté par SYS demanderait environ 105 à 480 µA dans le rappel de MR maintenu bas, pour 3,16 à 4,8 V et 30 à 10 kΩ. Ces alternatives restent documentaires.

|Banc LTspice|Cas|Observation|
|---|---:|---|
|[seuil](seuil.csv)|192|Sur les 64 cas de chaque capacité, EN maximal à froid de 0,948 V sans C402, 0,412 V à 330 pF et 0,383 V à 3,3 nF. Cette dernière valeur laisse 17 mV de marge. Minimum en marche de 1,229 V avec 3,3 nF.|
|[coupure](coupure.csv)|128|À 3,3 nF, EN minimal de 1,227 V en marche. Après la demande à 2 ms, dernier passage descendant à 0,4 V entre 310 et 739 µs. Une nouvelle pointe de 10 µs à 17 ms ne remonte VDD de U401 qu’à 1,204 V au plus.|
|[limite](limite.csv)|120|Avec 0,599 V initial et 2 pF de couplage, EN atteint 0,402 V dès 1,2 µA de fuite totale. Si QUAL descend à 2,4 V en marche, EN peut tomber à 1,105 V même à 1 µA. Le stress à 0,899 V suppose une sortie indéterminée au-delà de 0,6 V pour évaluer la sensibilité à une perte de garantie.|

Le [TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf), page 6, impose 0,4 V au plus et 1,2 V au moins. La fuite de 1 µA est une hypothèse globale de carte. L’écart à 0,4 V ne prouve pas une commutation. Les bancs injectent des fronts de 5 V sur 2 à 10 pF. Ils ne reproduisent pas les retours des lignes de données, l’ESD ou la mise en charge physique.

**Limite déterminante.** Les 120 à 350 ms du premier banc sont imposées après 250 µs de stabilisation. Les sorties suivent un modèle comportemental, sans modèle constructeur interne. Le dernier franchissement montant de 2,383 V par VDD survient au plus 163 µs après la commande. Le modèle de coupure part d’un état déjà validé, applique un délai de 20 ou 150 µs et maintient l’inhibition après coupure. Seuls 20 µs typiques sont documentés. Cette construction ne démontre ni l’absence d’impulsion interne ni la valeur maximale du délai. Les 495 ms minimales du masque de KILL laissent environ 144 ms après le dernier passage à 1,2 V, avant déduction de la montée réelle du convertisseur et de PG. Le comportement pendant une chute de PG brève reste ouvert.

Le [SN74HCS00-Q1](https://www.ti.com/lit/ds/symlink/sn74hcs00-q1.pdf) spécifie VOH ≥ SYS − 0,1 V à 20 µA. Dans les 64 cas à 3,3 nF, le courant stabilisé simulé reste sous 18,77 µA, mais le prélèvement typique de 15 µA pendant 200 µs du superviseur porte la demande à 33,11 µA. Le courant de charge initial de C401 atteint 4,63 mA avec le pilote idéalisé. Mesurer le creux sur PILOTE et le comportement de PG_KILL. Ne pas extrapoler la garantie à 20 µA.

## 3. Impact et contrôles

Conserver la projection Ac de H37 comme comparaison, sans option RGB. Le témoin à seuil passe de 118 à 122 poses et conserve 51 codes. U401 remplace le code libéré en réutilisant la valeur de R89 sur R85. Encombrement cumulé ajouté de 19,01 mm², coût indicatif supplémentaire de 0,3102 à 0,5242 USD hors assemblage. Les 1213,88 mm² de rectangles ne prouvent pas le placement double face ni l’accès mécanique.

Après les simulations, génération de deux feuilles de comparaison et de leurs placements temporaires sur un contour unique de 42 × 19 mm, quatre couches, résistances et condensateurs 0402 ou 0603. ERC sans erreur, 77 et 83 broches vérifiées. Parité et géométrie DRC sans écart à 0,15 et 0,20 mm. Les 50 et 54 liaisons internes restent ouvertes, retour DRC 5. Contrôle visuel des PDF. Les quatre couches sont une limite, sans attribution de pistes à ce stade. Aucune modification du schéma produit.

## 4. Reproduction

Exécuter les quatre fichiers .cir avec LTspice 26.2.1 en mode batch. Lancer ensuite python3 controle.py pour les mesures SI, python3 generation.py sous KiCad 9 puis python3 budget.py. Le générateur repart des scripts de H39 et écrase uniquement les feuilles témoins de H40. Les colonnes finales de bilan.txt pour limite donnent fuite supplémentaire, couplage, maxima au repos pour 0,599 puis 0,899 V, minima utiles pour 2,635 puis 2,4 V. Les 824 essais sont des scénarios déterministes. Les vérifications d’assemblage, l’humidité, la température et le comportement du lot vierge demeurent à mesurer.
