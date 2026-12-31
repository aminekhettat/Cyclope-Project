# H36 · Réponse de SYS à une pointe radio

**Écart utile au dimensionnement.** Avec 110 mΩ au total, le modèle à puissance constante prévoit 3,2043 V et le modèle à découpage descend à 3,1987 V. La cible de 3,20 V est manquée de 1,3 mV, sans franchissement de 3,15 V. Une marge de quelques millivolts dans un calcul moyen ne suffit pas pour autoriser la conception.

**Bilan final.** Neuf configurations physiques sur neuf et dix exécutions vérifiées, dont une comparaison des solveurs à 90 mΩ. Les fichiers sources du lot initial restent conservés.

## Conditions et état du calcul

Reprise du [banc H35](../35-pack/packH35.cir) avec le modèle TPS63802_TRANS de TI adapté en P1F, même empreinte que H07. Tension amont de 3,32 V. Charge de sortie de 65 à 858 mA, montée sur 5 µs puis plateau de 100 µs. Fenêtre de 570 à 675 µs. Les fils et les deux contacts sont des résistances. Ni le pack protégé, ni le PMIC, ni le superviseur ne sont modélisés en détail. Les cas 60 mΩ hors faisceau représentent des limites optimistes en dehors de la grille de résistance des cellules du calcul sur deux heures.

|Cas|Hors faisceau|Fils aller-retour|Contact unitaire|SYS min|ESP min|Temps continu sous 3,15 V|
|---|---:|---:|---:|---:|---:|---:|
|0 trap|60 mΩ|10 mΩ|10 mΩ|3,2197 V|3,1360 V|0|
|1 trap|150 mΩ|10 mΩ|10 mΩ|3,1228 V|3,1258 V|15,63 µs|
|2 trap|460 mΩ|10 mΩ|10 mΩ|2,7320 V|3,0965 V|98,99 µs|
|3 Gear|60 mΩ|10 mΩ|20 mΩ|3,1987 V|3,1339 V|0|
|0 Gear, contrôle|60 mΩ|10 mΩ|10 mΩ|3,2199 V|3,1360 V|0|
|4 trap|150 mΩ|10 mΩ|20 mΩ|3,0998 V|3,1231 V|92,87 µs|
|5 Gear|460 mΩ|10 mΩ|20 mΩ|2,7019 V|3,0948 V|99,00 µs|
|6 Gear|60 mΩ|30 mΩ|20 mΩ|3,1773 V|3,1311 V|0|
|7 Gear|150 mΩ|30 mΩ|20 mΩ|3,0775 V|3,1204 V|94,24 µs|
|8 Gear|460 mΩ|30 mΩ|20 mΩ|2,6712 V|3,0933 V|98,93 µs|

À 530 mΩ, SYS reste sous 3 V pendant 94,50 µs consécutives, PG reste au-dessus de 3,146 V et le courant de source atteint 1,224 A. Une seule des neuf configurations tient le critère SYS de 3,20 V. Le minimum ESP reste au-dessus de 3 V dans chaque cas. Cette observation ne garantit pas la tenue de la caméra ni le maintien de la logique alimentée par SYS.

[Relevés complets disponibles](chemins.csv). Les durées continues sont la somme des intervalles entre deux échantillons successifs bas avant le premier retour haut, sans interpolation. P_contact_mW est la perte par contact durant la fenêtre et P_fil_mW celle des deux fils. Les puissances ne sont pas des moyennes sur deux heures. La rampe avec 490 mΩ passe 93,67 µs consécutives sous 3 V, PG restant au-dessus de 3,149 V. Le risque de coupure par le superviseur SYS existe même si la sortie paraît valide. La courbe de rejet des transitoires et la propagation réelles restent à mesurer conformément à [H18](../18-sys/README.md).

### Incident de convergence

Le balayage d’origine s’est immobilisé vers 347,467 µs au cas 3. Cent mille points ne couvraient plus que 6,1 ps. Le processus de ce banc a été arrêté après contrôle des pas, des variables et du numéro du cas. Les [pas observés](stagnation.txt) et le [journal incomplet](interruption.log) ne donnent aucun verdict sur ce quatrième cas. Les trois premières séquences achevées sont archivées dans [initial.npz](initial.npz) pour la fenêtre utile. Les avertissements sur le coefficient d’émission de la diode du modèle TI sont conservés.

Le cas 3 a abouti en mode Gear. Le cas 5 en trap a progressé de moins de 1 ps pour 10 000 pas près de 340,526 µs. Une seconde série en Gear a donc couvert les cas 5 à 8 sans modifier les paramètres électriques. Seuls les calculs terminés figurent au bilan. Les résultats trap supplémentaires de cette tentative ne sont pas requis pour reproduire les neuf configurations.

[Comparaisons à méthode identique](variations.csv). Le cas 0 donne 0,193 mV de différence de SYS entre intégrateurs. Ce contrôle ne borne pas les autres cas. Doubler les résistances de contact retire 21,21 ou 22,95 mV aux minima de SYS dans les deux paires disponibles. Porter les fils de 10 à 30 mΩ retire 21,39 ou 30,70 mV. Les valeurs sont des tendances du modèle à commutation, sans essais de vibrations ou de vieillissement réels.

## Sensibilité et choix d’essai

Le [budget de résistance](garde.csv) vient de R = (3,32 − U) × U × 0,84 / (3,3 × 0,858). Les marges de 10 et 25 mV sont des stress et non des garanties du convertisseur. Pour 3,225 V, il reste 90,9 mΩ au total, dont 20,9 mΩ hors faisceau avec la liaison à 70 mΩ. La cellule seule est supposée à 120 mΩ au minimum dans le calcul d’autonomie. À cette tension basse de batterie, il faut donc éviter la pointe ou accepter un arrêt anticipé, sous réserve d’arbitrage. Ne pas abaisser le seuil de protection sur la seule foi de la simulation.

Sur B à 858 mA, en partant à pleine charge, la [reclassification](sensibilite.csv) passe de 135/135 à 133/135 décharges de deux heures si le critère monte à 3,225 V. À 60 % de charge initiale, elle passe de 83/135 à 77/135. La température peut être plus limitante. Instrumenter l’appel de courant, la durée de transmission et l’instant de début d’acquisition sur la même base de temps. Comparer acquisition et radio simultanées puis séquencées, sans réduire la cadence minimale de cinq images par seconde.

## Reproduction

1. Rejouer le lot H35 ou utiliser initial.npz. Le script conserver.py prend le RAW d’origine identifié par empreinte.txt, le découpe aux changements de temps et garde uniquement les trois fenêtres complètes. Dans l’archive, t est le temps LTspice en secondes, v contient ESP, PG, SYS et le courant signé de la source Vsys. Prendre la valeur absolue du temps et inverser le signe du courant pour obtenir la consommation.
2. Exécuter python3 reprise.py puis python3 complement.py. Pour reproduire la série retenue, utiliser chemin3H36, chemin0H36, chemin4H36 et gear5H36 à gear8H36. Copier les .cir dans le répertoire de calcul contenant TPS63802_TRANS.LIB. Lancer LTspice 26.2.1 en mode -b sur chaque fichier. Rapatrier les .log terminés en retirant les chemins absolus. Ne pas confondre le cas 0 de contrôle avec une dixième combinaison physique.
3. Exécuter python3 depouiller.py avec le répertoire contenant les RAW unitaires puis l’option --final. Exécuter python3 comparer.py pour les paires. Les six mesures principales de chaque journal sont rapprochées des traces à 1 mV ou 1 mA près. Le champ delta_mV compare le minimum simulé à la valeur de la racine haute à rendement constant. Exécuter python3 sensibilite.py après autonomie.py.
