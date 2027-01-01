# H97 · Quelle marge reste-t-il à la caméra avec une pointe de 400 mA ?

**Décision.** Garder la liaison directe pour la première mesure instrumentée. Ne pas ajouter de condensateur sur la monocarte pour compenser à l’aveugle le découplage de la nappe. Demander la capacité effective du module et l’impédance des conducteurs avant de choisir la caméra de série. Aucune modification du schéma ni du routage.

[Exigences](exigences.md) · [AMDEC](AMDEC.csv) · [Comparaison](comparaison.csv) · [Seuils vidéo](marges.csv) · [Résistances](resistance.csv) · [Découplage](local.csv)

## 1. Résultat du calcul à commutation

Le cas 0 de [Gear H94](../94-capture/gearH94.cir) est terminé. La [trace](trace.txt) représente 335 102 points sur 760 µs. Les [extrema par microseconde](formes.csv) couvrent le démarrage, le palier et la retombée. Le cas 2 est séparé et reste exclu de ce rapport. Le cas 0 reprend la source de 3,32 V, la résistance de 520 mΩ et le pont au coin bas de [H07](../07-conversion/README.md).

|Sollicitation agrégée|Minimum de SYS en charge|Minimum au WROOM en charge|Maximum au WROOM après la pointe|
|---|---:|---:|---:|
|858 mA, trapèzes H07|2,687 V|3,094 V|3,449 V|
|400 mA, Gear H94|3,074 V|3,223 V|3,284 V|

Le courant passe de 65 mA au palier en 5 µs à partir de 570 µs et redescend à partir de 675 µs. Le modèle TPS63802 adapté de TI conserve l’avertissement de coefficient de diode. Le calcul à 400 mA utilise Gear avec des tolérances et un pas différents du calcul H07. La contribution du solveur au changement reste à isoler. Ces deux scénarios ne permettent pas d’attribuer l’écart au Wi-Fi ni de fixer un seuil logiciel de 400 mA.

### Niveaux des onze lignes

Les [36 enveloppes](marges.csv) recalculent les seuils du WROOM sur les profils de nappe H65 sans contact dégradé. Pour un haut à 95 % de DOVDD et les 65 profils qui respectent les rails, le minimum après la pointe passe de −12,15 à +112,09 mV. À 90 % de DOVDD, il manque encore 23,11 mV dans le cas à 400 mA. Seulement 48 des 65 profils présentent une marge haute positive à ce niveau. L’hypothèse de niveau haut reste à vérifier sur D0 à D7, PCLK, HREF et VSYNC. Les délais H85 demeurent applicables.

Les [24 simulations ngspice](ng.csv) rejouent les extrema à 400 mA avec le réseau H94. Les [huit enveloppes](nappe.csv) recouvrent deux sources possibles pour ALDOIN, deux chutes de régulation et deux résistances de conducteur. Les huit marges vidéo sont positives à 95 %, mais seuls quatre cas satisfont les trois rails. Les résultats identiques sur SYS et V33 proviennent de la régulation maintenue dans ce scénario. Ils ne justifient aucun changement du câblage d’ALDOIN.

## 2. Limite de résistance et placement des capacités

Le [module IADIY DCM3M120M7, révision 0.9, page 3](https://www.iadiy.com/image/catalog/IADIY/products/camera-module/fpc-dvp-camera-module/DCM3M120M7/fpc-dvp-camera-sensor-module-DCM3M120M7.pdf?_t=1744598574#page=3) indique AVDD en 4, DVDD en 10, DOVDD en 11 et DGND en 15. Le document ne fournit pas les capacités effectives au capteur nécessaires pour valider cette hypothèse.

Le premier [banc LTspice](limiteH97.cir) teste 20 cas de [résistance et parasites](limiteH97.log). DOVDD part de 2,716 V. Les résistances dynamiques et d’interrupteur valent respectivement 250 et 175 mΩ. Le cœur consomme 80 mA et partage DGND avec les E/S. Si l’aller et le retour valent chacun R, la limite continue pour une réserve M vaut

    Rmax = (0,016 − M − 0,425 × I_IO) / (2 × I_IO + 0,080)

Courants en ampères, M en volts, R en ohms. Le modèle suppose des masses analogique et numérique séparées dans la nappe. La résistance comprend pistes, contacts et conducteurs. À 12,8 mA, la limite vaut 100 mΩ sans réserve et 52,65 mΩ avec 5 mV. À 16 mA, elle descend à 82,14 et 37,50 mΩ. Le critère de 5 mV est exploratoire. La vérification à 7 µs concorde avec le bilan continu à moins de 0,1 mV. Un critère de résistance seul ne couvre pas le creux transitoire.

Le second [banc LTspice](localH97.cir) conserve 40 mΩ par conducteur et fait varier la position du découplage dans [24 scénarios](localH97.log). Exemple à 25 nH par conducteur et 16 mA en IO.

|Capacité IO sur carte|Capacité IO au module|Capacité locale sur chacun des deux autres rails|DOVDD min|Pire marge des trois rails|
|---|---|---|---:|---:|
|1 µF|100 nF|100 nF|2,679 V|−20,75 mV|
|1,9 µF|100 nF|100 nF|2,679 V|−21,01 mV|
|4,7 µF|100 nF|100 nF|2,679 V|−21,22 mV|
|1 µF|1 µF|100 nF|2,705 V|+2,25 mV|
|1 µF|1 µF|1 µF|2,704 V|+4,38 mV|
|1 µF|2,2 µF|2,2 µF|2,705 V|+4,78 mV|

La paire à capacité totale IO de 2 µF montre l’effet de sa position. Le courant de front traverse l’inductance de nappe si la capacité est sur la carte. La configuration avec 1 µF local par rail constitue une hypothèse à vérifier sur module prémonté. Aucune carte supplémentaire, aucune intervention locale sur la nappe. Ces simulations ne traitent pas l’ESL des condensateurs, la boucle réelle des ALDO ni la stabilité au démarrage sous charge accrue.

## 3. Essais de réception à allouer

- Hardware. Obtenir le schéma de découplage et les valeurs effectives sous tension et température. Relever en quatre fils la résistance de chaque trajet, connecteur compris, puis répéter après vibrations. Caractériser séparément l’aller et le retour commun.
- Intégration 3D. Maintenir le verrou J2 accessible, le rayon de courbure et les renforts sans contrainte. Contrôler que la fixation n’altère pas les contacts en position droite et gauche.
- Firmware ESP32. Comparer les acquisitions avant association Wi-Fi, en connexion active et sous retransmissions selon le [protocole H94](../94-capture/banc.md). Pour chaque cas relever le courant réel, les tensions aux deux extrémités, le plus faible VOH et le délai des onze retours. Bloquer la réception sur une seule violation.

## 4. Reproduction

Depuis ce dossier, extraire.py prend le RAW Gear H94 avec le circuit, le modèle et le journal à proximité. Le script vérifie la source et utilise seulement la première séquence complète. Les données archivées permettent de reprendre directement à rejouer.py avec ngspice 45.2, puis analyse.py. Exécuter limite.py et decouplage.py dans cet ordre. Après simulation des deux fichiers .cir dans LTspice 26.2.1, lancer resistance.py. Le circuit de limite réutilise le réseau H64. Les deux bancs de nappe à 2,716 V supposent une régulation acquise et ne doivent pas être extrapolés aux creux de SYS à 858 mA.
