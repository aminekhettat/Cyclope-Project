# H42 · Corriger le défaut d’ouverture de R416

**Résultat partiel.** La modification empêche une résistance R416 ouverte de transmettre l’alimentation à EN dans les grilles essayées. L’ensemble reste refusé comme cible produit, car la libération simultanée des sorties du superviseur suffit à provoquer un départ. Le coût et le nombre de poses restent supérieurs à ceux de H37.

[Schéma de comparaison](Verrou.pdf) · [Mesures](bilan.txt) · [Budget](budget.txt) · [Ruptures de piste](ruptures.csv) · [AMDEC](AMDEC.csv) · [Point de départ H41](../41-double/README.md)

## 1. Modification de la commande

Dans H41, R89 alimentait directement EN. R416 servait uniquement à tirer EN à la masse par trois sorties à drain ouvert. Son ouverture supprimait les trois inhibitions sans couper l’apport depuis SYS. Dans H42, le chemin prévu est **SYS → R89 → BRIDE → R416 → EN**, avec R85 et C411 toujours entre EN et GND. Les sorties de U81 sont réunies sur BRIDE. En cas d’ouverture de R416, R85 maintient EN bas. R89 passe à 64,9 kΩ ±0,1 % [C852880](https://jlcpcb.com/partdetail/C852880), 415 pièces lors du relevé. R85 conserve 45,3 kΩ.

L’autorisation reste soumise au profil de lot de l’AXP2101, à la validation de la touche de H41 et au contrôle des autres retours parasites. Les bancs isolent la portion entre SYS et EN. Ils ne constituent pas une validation du chargeur ni du démarrage du convertisseur. Les limites de [TI pour le TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf) restent 0,4 V à l’arrêt et 1,2 V en marche.

## 2. Essais de composants ouverts

Chaque banc croise six états et 64 combinaisons par état. Les modes sont 0 sain, 1 ouverture de R416, 2 ouverture de R85, 3 perte de C411 avec 15 pF résiduels, 4 ouverture de R89 et 5 trois sorties inactives. Une résistance ouverte est modélisée par 1 TΩ. Les conditions de SYS, les fuites et la capacité couplée de 2 pF sont des hypothèses déterministes. Les valeurs d’un même banc sont en partie corrélées. Le signal de commande est imposé. Aucun modèle interne du [TPS386000](https://www.ti.com/lit/ds/symlink/tps386000.pdf) n’est utilisé.

- [Premier banc](ouvert.csv), R416 de 1 kΩ, C411 de 10,5 nF, sortie équivalente de 400 Ω. Les fuites sont regroupées sur EN, ce qui surestime la contribution des drains si R416 s’ouvre. Dans les 64 cas de cette panne, EN reste sous 0,097 V avant commande. H41 franchissait 1,07 V dans les 64 cas.
- [Fuites séparées](fuites.csv), 9,5 nF et 20 Ω. Les 900 nA des trois sorties sont appliqués sur BRIDE. Avec R416 ouverte, le maximum avant ordre tombe à 0,056 V. Une ouverture de R85 conduit à une pointe de courant de 4,919 mA au moment de couper, proche des 5 mA absolus pour une sortie unique. Le courant total des trois drains est compté comme si un seul le fournissait.
- La borne statique conservatrice à 0,9 V juste avant la garantie du superviseur ajoute une injection égale à 5 V × 2 pF / (9 500 pF + 2 pF). Avec 1,2 µA de fuite sur EN, le résultat de 0,40037 V dépasse la limite bien que le premier maximum transitoire soit inférieur. R416 de 2,2 kΩ, déjà dans la nomenclature, ramène cette borne à 0,39673 V. Une dérive supplémentaire indépendante de ±0,4 % laisse 1,52 mV. C’est une sensibilité théorique et la marge dépend de la capacité réelle de couplage.
- [Ajustement](ajustement.csv), R416 de 2,2 kΩ et palier initial à 0,89999 V. EN atteint 0,39653 V à froid, reste au-dessus de 1,214 V en marche dans les cas sains et revient sous 0,019 V dans la fenêtre après arrêt. Le courant de décharge simulé avec R85 ouverte tombe à 2,300 mA au plus. Dans cette même panne EN peut atteindre 0,939 V à froid. La perte de C411 fait manquer le niveau haut dans 32 cas sur 64. Avec les trois drains inactifs, 64 cas sur 64 franchissent 1,07 V avant ordre et le maximum est de 1,994 V arrondi vers le haut. Écarter cette solution pour le produit.

## 3. Allocation au PCB et limite de la parité

Deux tracés peuvent produire la même netlist. Avec une dérivation commune depuis la ligne R89–R416 vers les trois broches, une rupture sur cette dérivation retire les trois protections et conserve la source. Pour un éventuel témoin, prévoir un passage continu de la plage 2 de R89 vers les plages 16, 17, 18 de U81 dans cet ordre puis vers la plage 1 de R416. Dans ce graphe, chacune des quatre coupures de piste interrompt la source vers EN. Le test ne couvre ni une soudure ouverte entre patte et cuivre, ni une perte de masse de U81, ni sa défaillance interne.

Le script liaisons.py lit les deux réseaux KiCad puis énumère quatre et cinq ruptures sur deux graphes hypothétiques. Il ne mesure pas un routage existant. Les positions des résistances ont été rapprochées des broches pour l’examen géométrique. Aucune piste ajoutée.

## 4. Contrôles et limites

Les trois .cir totalisent 1 152 simulations LTspice. Exécuter en mode batch puis lancer python3 controle.py. Le bilan contient le banc, le mode, le maximum à froid, le maximum avant commande, le minimum en marche, le maximum après arrêt, la pointe de courant à la coupure en ampères et les nombres de franchissements avant commande et de niveaux hauts insuffisants. Les commandes de mesure sont dans les .cir.

Lancer ensuite python3 empreinte.py, python3 schema.py, python3 placement.py, python3 liaisons.py et python3 budget.py sous KiCad 9. Sur la feuille de comparaison à 2,2 kΩ, ERC nul et 84 broches reliées vérifiées. Parité et géométrie DRC sans écart à 0,15 et 0,20 mm. Les 58 liaisons ouvertes produisent le retour 5 attendu. Projection temporaire seule, 42 × 19 mm, quatre couches et passifs 0402 ou 0603. Le bilan global conserve 53 codes pour 124 poses et 13,42 à 21,18 USD de composants hors assemblage. Aucune modification du produit. Les autres risques de H41 restent ouverts.
