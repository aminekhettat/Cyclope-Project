# F2, F3 et F7 · Perte de commande de GPIO39

**Proposition pour le banc IN6** — remplacer uniquement R401 de 4,7 kΩ par 1,33 kΩ sur Filtre 71. La variante Marge conserve les commandes précédentes. Cette résistance protège le cas où l’ESP32-S3 libère GPIO39. Un programme figé maintenant GPIO39 haut laisse U401 actif. La surveillance matérielle indépendante reste à étudier. Ne pas raccorder de capteur ni porter l’appareil.

[Schéma](Principal.pdf) · [Marge](KiCad/Marge/Principal.kicad_pro) · [Eco](KiCad/Eco/Principal.kicad_pro) · [Limite](KiCad/Limite/Principal.kicad_pro) · [Témoin Filtre](../71-rappels/KiCad/Filtre/Principal.kicad_pro) · [Composants de Marge](ensemble.csv)

## Quel état est sûr ?

La pastille 32 de U4, GPIO39 ou MTCK, pilote IO_RESET_N de U401. La [fiche ESP32-S3 v2.2, tableau 2-1, note 7](https://www.espressif.com/sites/default/files/documentation/esp32-s3_datasheet_en.pdf) indique un rappel haut possible selon EFUSE_DIS_PAD_JTAG. Sa valeur typique est de 45 kΩ. Le [TCA9538, §6.3 et §6.7](https://www.ti.com/lit/ds/symlink/tca9538.pdf) réclame un niveau bas inférieur ou égal à 0,2 × V33 et un niveau haut supérieur ou égal à 0,8 × V33 dans la plage étudiée. La durée basse minimale spécifiée est 4 ns. La marge de niveau doit être tenue pendant toute la demande de reset.

Le [modèle de libération](liberation72.cir) place la broche haut, puis la libère à 5 µs avant une mise à zéro forcée après 20 µs. Une fuite vers le rail opposé contrarie le niveau recherché. À haute impédance, la conductance G vers V33 est la somme des inverses du rappel interne et de la résistance de fuite. La tension finale vaut (V33 × G + 2 µA) / (G + 1/R401). Le [calcul indépendant](bilan.py) retrouve les 288 valeurs de repos LTspice à moins de 0,1 mV. Cela vérifie le calcul, sans caractériser la carte réelle.

## Résultats à haute impédance

|R401|1 MΩ|47 kΩ|10 kΩ|1 kΩ|Marge minimale à 10 kΩ|
|---|---:|---:|---:|---:|---:|
|4,7 kΩ|18/18|12/18|0/18|0/18|−751,7 mV|
|2,2 kΩ|18/18|18/18|6/18|0/18|−158,1 mV|
|1,5 kΩ|18/18|18/18|18/18|0/18|58,9 mV|
|1,33 kΩ|18/18|18/18|18/18|0/18|110,2 mV|

La marge est le minimum de 0,2 × V33 − V(IO_RESET_N) entre 7 et 19 µs. Chaque colonne de fuite combine trois alimentations de 3 à 3,6 V, deux extrêmes à ±1 % et trois rappels internes, absent, typique ou deux fois plus conducteur. Ce dernier est une hypothèse. Les 144 autres cas du [journal](liberation72.log) maintiennent la broche activement haute pendant la fenêtre. **Aucune valeur ne force le reset dans ces 144 cas.** La mise à zéro forcée finale ne représente pas une récupération autonome. [Données](liberation72.csv).

Le pilote de sortie de 50 Ω et la charge de 100 pF sont des hypothèses. Le niveau haut minimal annoncé par Espressif à charge haute impédance est égal au seuil haut de U401. La marge calculée sous charge reste à mesurer. La simulation ne modélise ni la logique interne de reset ni les variantes de démarrage ROM. Une remise à zéro de U401 seul alors que le processeur continue est couverte par les [injections logicielles du lot 70](../70-sequence/README.md).

## Peut-on économiser sur les autres rappels ?

La [seconde simulation](cout72.cir) compare 96 combinaisons selon les critères du [lot 71](../71-rappels/README.md). Eco remplace aussi R208 par 1 kΩ et R301 par 2,2 kΩ. À 10 kΩ de fuite, les deux réseaux passent 12/12 mais la marge minimale de relecture au repos tombe de 87,1 à 21,9 mV. À 1 kΩ tous échouent. [Journal](cout72.log) · [Mesures](cout72.csv) · [Synthèse](bilan.txt).

|Version|R401|Puissance statique des rappels en marche à 3,3 V|
|---|---:|---:|
|Filtre 71|4,7 kΩ|38,27 mW|
|Limite|2,2 kΩ|40,90 mW|
|Eco|1,5 kΩ|40,16 mW|
|Marge|1,33 kΩ|44,14 mW|

Le [calcul](achats.py) inclut cette fois R401 en plus des cinq commandes. Eco récupère près de 4 mW par rapport à Marge mais dépasse encore le témoin. Marge ajoute 5,87 mW au témoin. Ces puissances supposent des sorties idéales et une caméra active en continu. Vérifier le bilan thermique avant toute sélection définitive.

## Reproduction et essais restants

Lancer python3 variante.py, python3 controle.py et python3 achats.py. Relancer les deux fichiers .cir dans LTspice puis python3 bilan.py. Les trois projets ont zéro violation ERC, DRC et parité, aucune liaison ouverte, avec cuivre conservé. Le [relevé JLCPCB](catalogue.csv) confirme les quatre références utilisées dans les substitutions, dont [C276261](https://jlcpcb.com/partdetail/C276261) déjà employée sur R120 et R201. Stock à revérifier à la commande.

Sur alimentation limitée et charges fictives, relever IO_RESET_N, PRE, VIO, AVDD, OE_N, USB500 et MR_N au démarrage puis lors de chaque type de reset. Relever en lecture seule l’état JTAG et les rappels du module. Ne pas modifier les eFuses. Injecter une coupure de GPIO39, une sortie bloquée haute puis la perte du bus et un défaut du processeur. Contrôler le maintien de la coupure après branchement USB, le bouton d’arrêt manuel indépendant et le non-redémarrage au retour de communication. IN6 et IN29 restent ouverts.
