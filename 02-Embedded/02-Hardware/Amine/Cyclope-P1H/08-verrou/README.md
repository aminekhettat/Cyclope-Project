# H08 · Empêcher un démarrage sans nouvel appui

**Décision provisoire pour A et B** — conserver la fonction de verrouillage indépendant dans la comparaison. Le circuit ci-dessous reste expérimental. Aucun changement de la carte de référence. Ni la fermeture du risque de réveil USB ni la réduction globale de nomenclature ne sont acquises.

## Fonctionnement proposé

1. SYS alimente directement le superviseur TPS3808G33, les deux bascules Schmitt SN74HCS74, la porte SN74AHC1G08 et le TPS3424A11C13A. Le seuil SYS étudié est de 3,024 à 3,116 V. Après retour valide, R81 sélectionne un délai de 180 à 420 ms. STOP_N regroupe les demandes d’arrêt à drain ouvert. R88 renforce la polarisation interne de MR. Vérifier le courant absorbé à zéro et la détection de coupure du fil. Le modèle commande SAFE idéalement.
2. SAFE bas efface les deux mémoires. Après relâchement, R83 et C81 retardent le front REL. La première bascule arme Q81 qui transmet alors la touche à PB. R84 limite la décharge de C81. R86 renforce le rappel de PB. Les quatre 100 nF découplent les quatre circuits. Vérifier les constantes avec le rappel R82 commun et les fuites après vieillissement.
3. C82 et C83 fixent les appuis court et long à environ 139 ms et 1,98 s. Le front DEM échantillonne ARM dans MEM qui pilote KILL avant la fin du masquage supposé de 495 à 605 ms. La combinaison EN = MEM ET DEM permet l’arrêt forcé même si MEM reste haut. R85 tire EN à zéro. Un défaut efface MEM même si DEM reste haut. Un nouveau front est alors nécessaire. Une touche se bloquant après armement peut imiter un premier appui valide jusqu’à l’arrêt long.
4. Le logiciel lit INT_N rappelé par R87 au 3,3 V. Avant arrêt normal il isole la caméra puis active STOP_N. Prévoir des coupures indépendantes pour la température et le blocage logiciel. Vérifier leur compatibilité avec programmation sur carte vierge. La mécanique doit garantir le retour de la touche après compression du joint et vibration.

## LTspice 26.2.1 · 201 cas, modèles comportementaux

|Banc|Cas|Résultat et limite|
|---|---:|---|
|verrouH08|36|12 scènes à trois jeux de délais. Transitions à ±2 ms. DEM seul 21/36, DEM conditionné par validité 24/36, verrou à mémoire 36/36. Voir transitions.csv.|
|relacheH08|24|PB au repos et enfoncé, fuite imposée de 0 à 10 µA. Rappel interne seul 3/12, 47 kΩ ajouté 12/12. MOS générique.|
|rebondsH08|24|Premier filtre avec 100 nF, quatre faux armements sur douze. Avec 1 µF, neuf retours bas insuffisants sur douze.|
|retourH08|45|47 kΩ et délai prolongé. Rebond de 5 ms accepté à tort dans 3/9 cas à 0,20 µF. Les quatre valeurs testées de 0,35 à 1,20 µF passent 36/36. Exiger une courbe de capacité effective en tension et température.|
|ensembleH08|24|Huit scènes à trois conditions couplées passent les fenêtres mesurées. SYS constant par essai.|
|rampeH08|24|Risque si la sortie de porte suit SYS sous 2 V. Dans 12 cas, SYS dépasse 1,8 V avec EN supérieur à 1,2 V pendant 6,1 à 6061 µs. Aucune preuve de démarrage réel.|
|pontH08|24|Alternative hors schéma, 56 kΩ série et 47 kΩ à la masse à 1 %, capacité 100 pF, fuites hypothétiques ±1 µA. Maximum 0,949 V arrondi par excès au départ et minimum 1,233 V en marche dans les fenêtres. Une résistance supplémentaire.|

Dans la scène 3, un défaut à 430 ms disparaît à 510 ms en plein masquage. Une simple porte réactive la sortie. Le verrou attend le nouvel appui à 4,1 s. Seule la scène 0 asservit la validité à USB. Les autres cas imposent la validité indépendamment. Les temporisations de calcul des fronts et les sources logiques idéales ne reproduisent ni le démarrage analogique ni les chemins parasites du chargeur. Le pont exploite le seuil montant EN de 1,07 à 1,13 V, mais dépasse le niveau bas logique garanti de 0,4 V. L’hypothèse que la porte tombe à zéro dès 2 V demande vérification. Vérifier aussi les descentes lentes et les rebonds de SYS.

**Limite supplémentaire** — à 3 V, un haut DEM limité à 0,7 SYS donne 2,1 V, sans marge face au seuil haut de la porte. Vérifier le seuil Schmitt de la bascule sur toute la plage, le courant réel, les fronts et le retour KILL. Les délais longs explorent une hypothèse ±20 % et les capacités ±5 %. Confirmer la tolérance fabricant. Aucun essai physique exécuté.

## KiCad et coût

Verrou.pdf et KiCad décrivent un bloc de la monocarte. Les ports de test virtuels sont exclus. 71 broches contrôlées, ERC 0, parité 0, DRC géométrique 0 avec **48 connexions à réaliser** (code 5). Projection temporaire sur 42 × 19 mm, quatre couches, 15 passifs 0402 ou 0603. Rectangle de placement 193,603 mm² soit 24,3 % d’une face. Les 13 codes pour 20 pièces représentent 2,0606 à 3,2669 USD de composants indicatifs, hors assemblage. La touche, la protection ESD, les coupures externes, les points de test et le reset ESP restent à compter. Aucun routage, contrôle PCBA complet, modèle de boîtier intégré ou validation RF. Ne pas additionner deux fois le TPS3424 déjà compté en H05.

Pour reproduire, exécuter chaque .cir en mode batch LTspice, garder les .log et le RAW binaire de verrouH08. Lancer `python3 -B controle.py verrouH08.raw` avec NumPy, puis `python3 -B schema.py` et `python3 -B placement.py` avec pcbnew et kicad-cli 9.0.8. Les CSV et rapports fournis permettent la revue sans relancer les outils.

Fiches de référence pour le [superviseur](https://www.ti.com/lit/ds/symlink/tps3808.pdf), les [bascules](https://www.ti.com/lit/ds/symlink/sn74hcs74.pdf), la [porte](https://www.ti.com/lit/ds/symlink/sn74ahc1g08.pdf), le [MOS](https://www.aosmd.com/sites/default/files/res/datasheets/AO3400A.pdf), le [bouton](https://www.ti.com/lit/ds/symlink/tps3424.pdf) et le [convertisseur](https://www.ti.com/lit/ds/symlink/tps63802.pdf).
