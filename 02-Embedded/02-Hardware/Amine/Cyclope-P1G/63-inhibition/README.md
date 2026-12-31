# F1, F5 et F6 · Que se passe-t-il si le rappel du chargeur se dessoude ?

**Retenir pour essai R125 de 5,1 kΩ en parallèle avec R101 de 10 kΩ.** La seconde branche rétablit l’inhibition après la perte d’une résistance. La rupture du contact CE sur U101 reste dangereuse. Ne pas autoriser la mise en charge sur une cellule réelle sur cette seule base.

[Carte](KiCad/Double/Principal.kicad_pro) · [Implantation 3D](Cyclope-Double.blend) · [Achats](ensemble.csv) · [Résultats détaillés](ouvertures.csv) · [Transitoires](fenetre.csv)

## Lire le schéma F02

Le [BQ24074 de TI, rév. N, brochage et caractéristiques électriques](https://www.ti.com/lit/ds/symlink/bq24074.pdf) autorise la charge lorsque CE est bas. L’inhibition exige au moins 1,4 V. Pour autoriser la charge il faut au plus 0,4 V. La zone intermédiaire ne donne aucune garantie. Le rappel interne vers la masse explique le danger d’une broche laissée en l’air. CE ne coupe pas la sortie système et ne remplace donc pas le verrou de marche.

Lorsque Q101 conduit, la tension de CE vaut approximativement SYS × Ron / (Ron + Rappel), en négligeant la résistance interne de 285 kΩ. Un rappel trop fort empêche le transistor de ramener CE à zéro. Un rappel trop faible laisse l’humidité tirer la broche vers la masse.

## Comparer les solutions

Les codes rev du [banc de décision](coins63.cir) désignent des variantes électriques dans ce lot. Les 720 points combinent 3 variantes, 10 défauts ou états, SYS à 3 et 4,4 V, résistance interne de 150, 285 et 500 kΩ, transistor à 10 et 200 Ω et deux extrêmes communs de tolérance ±1 %. Les extrêmes de résistance interne et du transistor sont exploratoires. Les minima et maxima par colonne peuvent provenir de cas différents.

|rev et rappel ajouté|CE min avec R101 ouverte|CE max en demande normale|Courant max des rappels en demande|Décision|
|---|---:|---:|---:|---|
|62 sans ajout|0 V|0,087 V|0,444 mA|Défaut initial|
|63 avec 2,2 kΩ|2,956 V|0,443 V|2,451 mA|Marge insuffisante|
|64 avec 5,1 kΩ|2,900 V|0,248 V|1,312 mA|Carte du lot 63|

Le premier essai à 2,2 kΩ atteignait 0,435 V. Le balayage étendu montre 0,443 V avec les résistances basses. La solution 5,1 kΩ ajoute environ 3,8 mW au pire en demande normale. Elle réutilise la référence C25905 du [relevé JLCPCB](../54-reprise/catalogue.csv), à reconfirmer à la commande. Aucun changement de module ESP32 ou de capteur.

|fault|Défaut injecté|Conclusion avec 5,1 kΩ|
|---|---|---|
|0, 1, 2, 7|Normal, R101 ouverte, R125 ouverte, seconde piste coupée|Les deux niveaux sont garantis dans le modèle sur les 96 points|
|3, 4|Contact CE ouvert ou Q101 en court-circuit|Perte d’inhibition|
|5, 6|Fuite de CE vers la masse de 10 puis 1 kΩ|Minimum 2,20 puis 0,677 V. Au second niveau la commande devient indéterminée|
|8|Branche de Q101 interrompue|Charge bloquée malgré la demande|
|9|Pont de soudure de 0,1 Ω sur R125|Jusqu’à 427 mA calculés avec source idéale, signal de danger pour Q101. La limitation réelle et la température sont inconnues|

Le [banc transitoire](final63.cir) vérifie séparément 264 séquences avec VBUS à 4,4 et 5,25 V. La commande revient en inhibition dans les 24 cas de surchauffe en service, avec au plus 7,58 ms cumulées sous 0,4 V après le front. Une fuite de VBUS vers la grille laisse 4 cas sur 24 sans inhibition garantie en fin de sollicitation. La sonde TS est imposée, le comparateur est idéalisé et la charge interne du BQ n’est pas modélisée. Vérifier la polarisation TS avec CE haut avant de statuer sur IN12.

## Contrôler les chemins communs

Les pistes de CE arrivent séparément sur In5 au via de coordonnées 116,45 × 66,50 mm. Ce via et la liaison finale vers U101.4 restent communs. La nouvelle branche SYS rejoint le cuivre existant en 111,65 × 68,15 mm avant C102. Le via SYS de R101 n’est plus indispensable. Une panne commune ne se traite pas en multipliant les résistances.

Le retour de D2 sur la face arrière garde son via et ses 0,778 mm. Le trajet sur la face avant vers le condensateur a été dévié. Le [test de sensibilité](esd63.cir) compare le retour initial à un détour de 0,886 mm abandonné. Le pic calculé passe de 24,91 à 25,38 V. Ce modèle simplifié exclut les courants de retour partagés et ne vaut pas essai IEC. Refaire les essais du [lot 02](../02-esd/README.md) sur assemblage fermé.

KiCad 9 contrôle les deux valeurs sans erreur ERC, DRC, liaison ouverte ou écart schéma-carte. Les 16 liaisons GPIO restent contrôlées. Blender ne relève aucune intersection de surface avec le nouveau corps parmi les 158 positions de carte. Ce contrôle géométrique ne prouve ni la tenue en vibration ni l’étanchéité.

## Reproduire et décider

Depuis ce dossier, lancer bash verifier.sh puis python3 controle.py et python3 enveloppes.py avec pcbnew. Charger le témoin Cyclope-1080 du lot 62 dans Blender en mode arrière-plan avec le script assemblage.py. Relancer les six fichiers .cir sous LTspice puis python3 bilan.py. Les bancs double63 et choix63 conservent les essais préliminaires, thermique63 correspond au premier rappel. Le script de calcul vérifie les cas attendus et conserve les contre-exemples.

Sur émulateur limité en courant, acquérir simultanément SYS, CE, TS, grille et courant batterie. Comparer les deux ouvertures simples puis la coupure commune avant et après vibrations. Exiger une inhibition effective sur défaut de température, y compris si le BQ perd la commande. Caractériser séparément la protection indépendante du pack. Pour le pont sur R125, commencer avec une résistance de substitution et une limitation externe adaptée aux valeurs admissibles de Q101. Arrêter dès la première limite atteinte. IN11, IN12 et IN24 restent ouverts.
