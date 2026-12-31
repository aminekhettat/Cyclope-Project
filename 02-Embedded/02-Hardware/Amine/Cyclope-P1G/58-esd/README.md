# F1, F2, F5, F7 et F9 · D1 sur le trajet USB D+

**Retenir 58 pour comparaison sur banc avec 55.** La branche de dérivation de D1 disparaît dans les deux orientations du câble. La distance parcourue depuis le connecteur augmente et le courant de décharge pénètre plus loin sur la carte. Cette contrepartie impose une mesure sur les rails et le verrou. ES1, ES4, IN1 et IN8 restent ouverts. Aucune autorisation de mise en production.

[Carte KiCad](KiCad/Passage/Principal.kicad_pro) · [Blender](Cyclope-ESD.blend) · [ERC](Passage-erc.rpt) · [DRC et parité](Passage-drc.rpt) · [Composants](ensemble.csv)

## Comprendre le changement

D1 et D2 restent des TPD1E05U06DPYR, C436349. Sur 55, la liaison vers R19 se sépare du chemin de D1 avant la protection. Une inductance de dérivation ajoute une tension L × dI/dt au point où part le signal vers le récepteur. Sur 58, D1 est passée de B.Cu à F.Cu au changement de couche de D+. R26 a été décalée de 0,28 mm en Y et 0,02 mm en X. Les premiers placements au dos empiétaient sur les zones d’occupation de C11 ou J1. Le premier placement en face avant entrait en conflit avec U4 et R26.

Le [graphe KiCad](chemins.csv) compte 1 mm par traversée complète. Sur un arbre de pistes, la branche vers la diode vaut la moitié de la somme des distances connecteur–diode et diode–résistance diminuée de la distance connecteur–résistance. Le calcul utilise les nœuds de piste les plus proches des centres de plage. Les quelques centièmes de mm dans le cuivre d’une plage ne sont pas modélisés.

|Carte et entrée|J1 vers protection, mm|Branche, mm|Maximum positif, V|Amplitude négative, V|
|---|---:|---:|---:|---:|
|55 D+ A6|4,08|4,08|48,07|39,62|
|55 D+ B6|7,13|6,11|60,76|52,09|
|55 et 58 D− A7|5,37|1,06|29,78|22,78|
|55 et 58 D− B7|6,27|0|25,16|18,16|
|58 D+ A6 et B6|8,91 et 7,91|0|21,50|14,50|

## Interpréter les mesures simulées

[160 cas](mesures.csv) dans [esd58.cir](esd58.cir). Le tableau donne les maxima au départ de la ligne protégée sous 5 A imposés. Les chemins 0 à 4 suivent les lignes du tableau. La caractéristique linéaire par morceaux reprend les points TLP de 1 et 5 A de la [fiche TI §5.4](https://www.ti.com/lit/ds/symlink/tpd1e05u06.pdf). Le plateau à 9 ns est contrôlé à 0,2 V près. La montée de 0,8 ou 2 ns, les 0,3 ou 0,7 nH/mm, le retour additionnel de 0,4 ou 1,2 nH et la charge 50 Ω avec 3 pF sont des hypothèses. Le modèle ignore la propagation depuis la prise, le couplage aux pistes voisines, le claquage dynamique et la protection interne de l’ESP32-S3. Les maxima ne sont donc pas des tensions prédites sur GPIO20.

**Séparer les retours.** Une première implantation géométriquement valide partageait le via de D1 avec le découplage C10 de V33 et le rappel R41 de RUN_EN. Deux vias supplémentaires portent le total à 307. Les trois traversées sont désormais distinctes. Les plans restent communs. Dans les [64 cas de couplage](partage.csv), si 10 % du courant traverse une inductance commune, l’excursion de V33 atteint 0,72 V contre 2,16 V à 30 %. Aucune fraction réelle ne se déduit du nombre de vias. Le calcul de RUN_EN suppose C41 référencé à une masse idéale et néglige les chemins parasites. Il ne démontre pas l’absence de réveil.

## Vérification et réception

1. Lancer esd58.cir puis partage58.cir en batch sous LTspice. Exécuter bash verifier.sh depuis ce répertoire avec KiCad 9, pcbnew et Blender 5. Les 16 interfaces caméra restent câblées, les 157 corps sont repris et les deux composants déplacés ne présentent aucun croisement de faces détecté hors PCB. La nomenclature des trois cartes reste identique au lot 55, avec 58 codes et 176 positions. Le stock reste à actualiser avant achat.
2. Les cinq [perçages concernés](percages.csv) sont seuls dans leurs plages respectives. D1 présente 75 µm de marge rectangulaire nominale entre trou et bord de plage. Demander l’examen du remplissage et de la métallisation [POFV JLCPCB](https://jlcpcb.com/news/free-via-in-pad-6-20-layer-pcbs-pofv), des tolérances, du masque et de la planéité. Contrôler la polarité après changement de face et les joints après vibration.
3. Comparer les deux cartes sur émulateur avec les deux orientations, USB présent et absent. Contrôler énumération, programmation, courant au repos et démarrage. Mesurer simultanément le résidu côté R19, V33 près de C10, RUN_EN et l’état du verrou. Rechercher une dégradation différée du courant de fuite et du port. Ne pas déduire une immunité système de la tenue catalogue d’une diode.
4. Appliquer le [plan VE1 à VE4](../02-esd/README.md) sur produit fermé, avec laboratoire, points accessibles, niveaux, critères et instrumentation établis suivant [IEC 61000-4-2:2025](https://webstore.iec.ch/en/publication/68954). Distinguer les essais de caractérisation sur carte des décharges directes et indirectes sur appareil représentatif. Vérifier également l’absence de mise en marche pendant la charge à l’arrêt et de restitution d’image périmée.
