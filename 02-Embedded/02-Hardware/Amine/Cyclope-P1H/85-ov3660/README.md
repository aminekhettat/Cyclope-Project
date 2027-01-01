# H85 · Interface OV3660 et ESP32-S3-WROOM-1-N16R8

**Choix de maquette.** Garder les onze retours directs comme première configuration à mesurer. Prévoir XCLK à 24 MHz derrière la porte commutée H60 et essayer 22 Ω sur R32. Comparer quatre rappels de 1,5 kΩ au DOVDD commuté. **Routage produit suspendu** tant que les niveaux et les retours en défaut restent ouverts. Aucun composant ajouté à la carte témoin.

[Exigences prioritaires](exigences.md) · [Interface KiCad et firmware](interface.csv) · [AMDEC](AMDEC.csv) · [Essais physiques](reception.csv) · [Catalogue](catalogue.csv)

## 1. Limites électriques et synchronisation

La [fiche OV3660, tableaux 8-3 et 8-4](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/OV3660_datasheet.pdf) spécifie DOVDD de 1,71 à 3,0 V. Le [module IADIY de H04](../04-camera/README.md) demande confirmation de son brochage et du cœur externe. **Ne pas appliquer 3,3 V à DOVDD.** Le cas 3,3 V représente une sortie adaptée côté WROOM. Les 1,62 V de VOH et 0,18 V de VOL publiés à 1,8 V ne garantissent pas les niveaux à 2,8 V.

La [fiche Espressif du WROOM, interface caméra et caractéristiques DC](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) fixe un maximum DVP de 40 MHz. XCLK est l’horloge fournie au capteur, PCLK celle renvoyée par le capteur. Commencer les essais à PCLK 12 puis 24 MHz si les registres du mode retenu le permettent. Contrôler le rapport PLL et mesurer GPIO8. À 48, 54 et 108 MHz, les simulations servent uniquement à examiner la dégradation hors spécification du récepteur.

Les [seize affectations](interface.csv) du pilote DFR1154 à 756007d diffèrent du témoin KiCad. D0 à D7 sur GPIO4, 5, 6, 7, 15, 16, 17, 18. PCLK sur 8, HREF sur 9, VSYNC sur 10. GPIO11 fournit XCLK, GPIO12 et GPIO13 pilotent RESETB et PWDN. SDA sur GPIO14 et SCL sur GPIO21. Le firmware existant demande 20 MHz sur GPIO5 et déclare RESET et PWDN absents. Prévoir un profil distinct dans CYCLOPE_GEN3_ESP32CAMSW. Vérifier que le pilote ne reconfigure ni les drains ouverts ni les rappels et ne lance pas XCLK avant l’autorisation H60.

### Niveaux

Le [calcul de 72 cas](niveaux.csv) emploie les limites projet 3,094 à 3,465 V. Il faut garantir plus de 2,599 V au niveau haut et moins de 0,774 V au niveau bas, avant réserve de bruit. La plage complète 3,0 à 3,6 V du WROOM demanderait 2,70 et 0,75 V. Résultats de sensibilité avec une excursion supposée de 5 à 95 % et masses alignées.

|Cas|Haut|Marge haute|Marge basse|
|---|---:|---:|---:|
|2,8 V direct|2,660 V|+61 mV|+634 mV|
|2,716 V direct|2,580 V|−19 mV|+638 mV|
|2,8 V vers entrée à seuils 2 et 0,8 V|2,660 V|+660 mV|+660 mV|
|Sortie 3,3 V simulée à 0,1 et 3,2 V|3,200 V|+601 mV|+674 mV|

La marge directe minimale est négative dès une baisse modérée. Les [retours de masse H65](../65-interface-dvp/README.md) imposaient jusqu’à 96,36 % de DOVDD avant bruit. Une cadence réduite ne corrige pas un niveau haut insuffisant.

### Temps disponibles

[LTspice vidéo](videoH85.cir) reprend les onze [longueurs KiCad](pistes.csv) de 6,16 à 20,95 mm. Modèle linéaire de sensibilité à 55 Ω, 6 ps/mm, retard nappe de 126 ps, source 35 Ω et 1 ns. Charges de 10 pF en direct, 5,5 pF pour une entrée de tampon illustrative. Sortie 3,3 V indépendante à 30 Ω et 10 pF, sans nappe. Pas de diaphonie ni de modèle IBIS OV3660. Les [37 réponses](video.csv) présentent un franchissement par sens dans ce cas. Le [balayage plus large H65](../65-interface-dvp/bilan.csv) reste applicable.

|PCLK|Avant le front direct|Après le front direct|Avant et après sur la seule sortie 3,3 V|
|---|---:|---:|---:|
|12 MHz|40,36 ns|40,32 ns|40,98 et 40,93 ns|
|24 MHz|19,52 ns|19,49 ns|20,15 et 20,10 ns|
|40 MHz|11,19 ns|11,15 ns|11,81 et 11,76 ns|

Les [180 fenêtres](fenetres.csv) comparent les dix autres lignes à PCLK, en supposant une commutation sur le front opposé, rapport cyclique 50 % et une garde numérique de 30 ps. Elles encadrent chaque front par VIL et VIH. Calcul de budget sur une réponse isolée, sans répétition rapide à chaque fréquence. Déduire le décalage d’émission réel, la gigue, les exigences de capture du WROOM et l’incertitude de mesure. Les deux côtés du tampon ont été simulés séparément. La sortie seule ne donne pas un délai de bout en bout.

### Solution de repli à un circuit

Le [SN74AVC16T245DGVR](https://www.ti.com/lit/ds/symlink/sn74avc16t245.pdf) C20147 couvre les onze voies dans un seul boîtier, environ 1,51 à 2,67 USD hors découplages. Entrées A sous DOVDD, B sous 3,3 V, deux DIR vers A→B, deux OE actifs bas inhibés par défaut sous VCCA. Fixer les cinq entrées A inutilisées à la masse. À 100 µA, VOH ≥ VCCO − 0,2 V et VOL ≤ 0,2 V. Même avec limites de rails indépendantes, marge haute de 295 mV et basse de 574 mV. L’isolation est spécifiée lorsqu’une alimentation est à la masse. La table de propagation couvre 2,3 à 2,7 V puis 3 à 3,6 V côté A. **Aucune interpolation garantie à 2,8 V.** Vérifier les entrées flottantes et les rampes. Aucune sélection définitive.

Le [SN74LVC16244ADGGR](https://www.ti.com/lit/ds/symlink/sn74lvc16244a.pdf) C7822 à 0,96–1,68 USD, sous 3,3 V, accepte VIH de 2 V et VIL de 0,8 V. Ses entrées peuvent flotter lorsque la caméra est éteinte. Inhiber les sorties ne traite pas la consommation des entrées. Ne pas ajouter onze résistances avant d’avoir mesuré et comparé la veille. Les trois TXU de H65 restent un témoin. Les deux circuits à seize voies exigent encore validation de l’empreinte et de la surface. Les cinq références consultées figuraient en stock.

## 2. XCLK et contrôles

Le modèle de sortie XCLK à 2,8 V est une enveloppe de Thévenin de 25 Ω vers 15 pF avec retard de 226 ps. Il ne valide pas la porte [H60](../60-autorisation/README.md). À 24 MHz, sans résistance, la simulation atteint −0,187 à 2,987 V. Avec 22, 33 et 47 Ω, les montées 10–90 % prennent 1,63, 2,15 et 2,79 ns. Commencer par 22 Ω C25092 à la source sur le site R32, actuellement 0 Ω. Mesurer fronts, gigue de 1 ns maximum à 24 MHz et absence d’impulsion tronquée. Le seuil 70/30 % du modèle côté capteur reste hypothétique.

Les [48 essais de drain ouvert](od.csv) utilisent DOVDD à 2,716 V, résistances majorées de 1 %, drain 50 Ω et fuite de 1 µA. Aucune remontée vers 3,3 V. La [table SCCB du capteur](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/OV3660_datasheet.pdf) fixe 300 ns à 400 kHz. Mesure prudente de 10 à 90 % de DOVDD.

|Rappel|Montée SDA à 75 pF|Courant maximal résistif à 2,884 V|Décision|
|---|---:|---:|---|
|1 kΩ|167 ns|2,91 mA|À 120 pF, 267 ns. Vérifier capacité de puits et VOL pendant ACK|
|1,5 kΩ|250 ns|1,94 mA|Premier essai à 75 pF ou moins|
|2,2 kΩ|367 ns|1,32 mA|Insuffisant à 75 pF|
|3,3 kΩ|552 ns|0,88 mA|Insuffisant à 75 pF|

À 1,5 kΩ et 75 pF, SDA atteint le VIH maximal du WROOM en 355 ns. PWDN avec rappel interne hypothétique de 45 kΩ à la masse atteint 2,626 V, marge de relecture ESP de 27 mV. À 10 kΩ internes elle devient négative. Les [rappels internes](rappels.csv) et le courant admissible du module sont à confirmer. Essayer quatre C25867 sur le rail commuté, avec maintien matériel de RESETB bas au démarrage et PWDN haut au repos. Cette proposition remplace les 4,7 kΩ de R24 et R25 du témoin et suppose deux rappels de commande. Recalculer les parallèles avec H60. Les deux lignes SCCB ont été sollicitées séparément. Vérifier le cycle complet et l’acquittement au banc, en commençant à 100 kHz.

## 3. Séquence et perte d’alimentation

[Banc normal](railsH85.log) à faible charge et [perte isolée](panneH85.log) en charge avec les deux TPS22917 et le TLV75515P de [H57](../57-arret-camera/README.md). Sources amont idéalisées, résistances de liaison 80 mΩ, modèles constructeurs avec avertissement de coefficient d’émission de diode. Le comportement réel de l’AXP et du module reste à qualifier.

1. Maintenir RESETB bas, PWDN haut, XCLK bas. Enclencher DOVDD, AVDD, DVDD à 1, 4 et 6 ms. Franchissements respectifs de 2,70 V, 2,60 V et 1,425 V à 1,517, 4,507 et 6,388 ms. Confirmer la stabilité au capteur et les rampes sous 5 ms avant de lancer les délais.
2. Exemple conditionnel suivant la figure 2-6 de l’OV3660. Si le cœur est stable à 6,39 ms, PWDN bas à 12 ms, démarrage XCLK ensuite, libération de RESETB à 13,5 ms puis SCCB à 34 ms au plus tôt dans cet exemple. Attendre au minimum 5 ms après stabilité du cœur, 1 ms après sortie de veille, 2 ms d’horloge et 20 ms après libération du reset. Ces commandes sont des consignes, les bancs de rails ne les génèrent pas.
3. Avant 40 ms, terminer la capture, imposer RESETB bas, arrêter XCLK à zéro et relâcher PWDN. Couper cœur à 40, analogique à 41 puis E/S à 42 ms. Passage sous 100 mV à 40,326, 41,499 et 42,502 ms. Ordre respecté dans ce cas seulement.
4. Si la source E/S s’effondre seule à 37 ms, DOVDD franchit 2,7 V en 7,08 µs. À 37,3 ms, AVDD reste à 2,794 V et DVDD à 1,497 V. Le pic vers la source idéale atteint 13,98 mA, composante capacitive comprise. Ordre perdu. Le firmware seul ne constitue pas une garantie de coupure.
5. Avec une fuite imposée de 15 µA, DOVDD éteint vaut 2,16 mV au repos. Quinze rappels parasites de 45 kΩ en parallèle représentés par 3 kΩ vers 3,465 V le remontent à 164 mV. Ce défaut volontaire interdit de compter sur les rappels du microcontrôleur.
6. [Sens inverse](retourH85.log). Avec DOVDD forcé à 2,8 V, V33 initialement nul, 44 µF et 150 Ω de charge, les onze sorties forcées hautes et les quatre commandes remonteraient V33 à 2,203 V en 999 µs. Avec les onze lignes isolées, il reste 132 mV par les quatre commandes de 1,5 kΩ. Modèle de diodes à seuil 0,3 V et résistances supposées. Ce stress démontre un chemin plausible sans prédire les courants du silicium. Vérifier les deux sens avant routage.

## 4. Reproduction et statut

[KiCad](kicad.csv) retrouve les connexions [P1E](pistes.csv), dix erreurs ERC connues sur U1, zéro erreur DRC, zéro connexion déclarée ouverte et parité correcte. Les variantes ne sont pas implantées. [Liste de réception](reception.csv) à compléter avec les données de garantie et mesures sur nappe.

Sur copie, exécuter `python3 controle.py` pour contrôler les exports. Pour les régénérer, lancer `/usr/bin/python3 ../16-dvp/pistes.py`, `python3 ../80-reprise/kcontrole.py`, `python3 interface.py`, `python3 video.py`, `python3 commandes.py` et `python3 sequence.py`. Le banc de panne est fourni séparément. Exécuter les cinq .cir avec LTspice 26.2.1, puis `python3 mesures.py DOSSIER_RAW` et `python3 controle.py`. Les fichiers vidéo et commandes nécessitent le format RAW binaire standard sans compression. Modèles locaux H57 non redistribués, empreintes SHA256 ci-dessous.

```
28e1f37410545013c0c55a2cbeebf688b1e776a76c5b67d316beaf8abe27e260  h48sw.lib
da29f863afa4b2319a1597f9700053a7df002e03bdbac7741534891d4acb0197  TLV75515P_TRANS.lib
```
