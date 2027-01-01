# H89 · Maintien des entrées vidéo et réseaux de 22 Ω

**Décision.** Conserver la liaison directe H85 pour la première mesure sur nappe. Garder le SN74AVCH16T245GR comme comparateur de laboratoire. Il traite les entrées flottantes et les seuils en fonctionnement, mais sa taille et l’état des broches pendant la perte de DOVDD empêchent de le retenir. Les trois réseaux de quatre résistances restent une option pour tout pilote vidéo nécessitant 22 Ω à la source. Aucun changement de la carte.

[Exigences](exigences.md) · [Brochage](broches.csv) · [AMDEC](AMDEC.csv) · [Catalogue](catalogue.csv) · [Budget](budget.csv)

## 1. Montage étudié

Le [SN74AVCH16T245, SCES587D](https://www.ti.com/lit/ds/symlink/sn74avch16t245.pdf) mémorise le dernier état des entrées non pilotées. TI déconseille les rappels sur les données avec maintien. Conserver les rappels des commandes SCCB, RESETB et PWDN qui restent hors de ce circuit. Comme en H86, les deux DIR vont à VCCA, les cinq entrées A inutilisées à la masse et les deux OE actifs bas sont rappelés ensemble par 10 kΩ à VCCA. Les cinq sorties B inutilisées sont laissées ouvertes dans cette étude. Faire confirmer cette allocation par TI avant toute implantation, car le texte générique du §10.2.1 recommande de relier aussi les sorties inutilisées à la masse. Vérifier tout risque de conflit de direction.

VCCA sur le cœur externe 1,5 V ±5 %, VCCB sur V33 du WROOM. Les entrées A tolèrent 0 à 3,6 V. DOVDD du capteur reste à 2,8 V. Ce choix exploite la plage de délai publiée au §7.7. Alimenter A directement par DOVDD éviterait de maintenir le bus par le cœur lors d’une perte du 2,8 V. Les tables de délai TI s’arrêtent à 2,7 V puis reprennent à 3,0 V. Exiger une garantie sur la plage réellement utilisée avant d’envisager ce raccordement.

Les seuils A sont 1,024 V au haut et 0,499 V au bas dans le pire cas de tension. Pour 10 à 90 % d’excursion et 2,673 à 2,884 V, réserves statiques de 1,382 V et 0,210 V avant bruit et charge. Vérifier également la capacité de l’OV3660 à vaincre le maintien. TI donne 125 µA pour la commutation à 1,6 V sur les deux alimentations et 500 µA à 3,6 V. Ces points ne caractérisent pas le couple 1,5 V et 3,3 V. Avec les deux rails à leur niveau normal, le seuil WROOM est couvert en sortie B à faible charge selon les conditions DC de TI.

## 2. Simulation LTspice et limites

[Modèle IBIS TI SCEM452](https://www.ti.com/lit/zip/SCEM452), boîtier DGG. Les 48 broches sont comparées au brochage TI. Le générateur utilise les parasites par broche, la capacité interne A de 4,64 à 5,87 pF, les résistances différentielles locales et les rampes B. La table de clamp d’entrée à 1,5 V se termine à 1,5 V. Pour ne pas extrapoler cette table à 2,8 V, le banc utilise un courant de maintien simplifié, limité à 125 µA, qui change de sens autour de 0,75 V. Ce modèle statique ne reproduit ni l’hystérésis réelle ni les clamps non linéaires. Les fronts A et B sont calculés séparément.

[264 mesures](courbes.csv) · [Bilan](bilan.csv) · [Budget temporel](timing.csv) · [110 fronts complémentaires](drive.csv)

|Cas|DOVDD et V33 en V|Z en Ω et vol en ps|Source A en Ω et front en ns|Charge B en pF|Reste à 40 MHz avec 22 Ω|
|---|---|---|---|---|---:|
|0 nominal|2,8 et 3,3|55 et 126|35 et 1|10|6,49 ns|
|1 lent|2,673 et 3,0|40 et 468|65 et 2|15|3,24 ns|
|2 rapide amorti|2,884 et 3,6|70 et 126|47 et 0,6|8|7,28 ns|

Au cas rapide, [le balayage de source](source.csv) comprend aussi les 20 Ω de H86. Les onze voies présentent des franchissements multiples à 20 Ω et descendent encore à −0,200 V à 35 Ω. Les trois valeurs 47, 65 et 85 Ω passent le tri. Il s’agit d’impédances équivalentes côté capteur. Aucun lien chiffré avec le réglage de force 0x302C n’est établi.

Sur B sans résistance, deux voies au nominal et onze au cas rapide dépassent les bornes de tri. Avec 22 ou 47 Ω en sortie, aucune alerte B dans ces cas. Le calcul retranche à la demi-période les derniers franchissements A et B, 3,2 ns pour la dispersion des délais TI de 0,5 à 3,7 ns, et 30 ps. À 24 MHz il reste au moins 11,57 ns dans les trois cas avec 22 Ω. Cette durée doit encore couvrir gigue, décalage d’émission, établissement et maintien. Vérifier la pente maximale de 5 ns/V, la forme de PCLK et l’excursion réelle, différente de celle des essais TI.

[Puissance](puissance.csv) dynamique indicative de 40,78 mW à 24 MHz, cinq voies équivalentes et 15 pF. Cpd A et B de 1 et 16 pF extrapolés des essais à tensions égales. Ajouter le courant statique, les pertes de conversion et l’effort du capteur. La consommation de veille ne se déduit pas de cette estimation. Les 45 µA maximum cumulés de la fiche sont donnés pour entrées aux rails et sorties sans charge.

## 3. Arrêt et perte du domaine caméra

[Les dix scénarios](defaut.csv) testent la perte de DOVDD depuis 2,8 V sur 1 µF. Un nœud équivalent représente une ou onze lignes initialement hautes à 1,5 V, avec 20 pF et 10 MΩ de fuite par ligne. Le maintien hypothétique est une source 1,5 V via 12 ou 100 kΩ. La diode éventuelle conduit au-delà de 0,3 V avec 50 Ω. Aucun de ces paramètres n’est garanti par OmniVision. Le maintien forcé peut surestimer le retour si la broche revient spontanément au niveau bas.

* Sans diode et avec 150 Ω de décharge, la tension de broche dépasse DOVDD + 1 V après 259 µs dans le cas a. C’est la [limite absolue de l’OV3660, tableau 8-1](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/OV3660_datasheet.pdf).
* Avec diode et maintien par 12 kΩ sur onze lignes, le cas b donne 0,962 mA de retour cumulé à 1 ms et DOVDD à 146 mV. Avec 100 kΩ, 0,129 mA et 22,6 mV. La présence et le comportement de la diode restent à établir.
* Supprimer la source de maintien à 50 µs évite ces alertes avec 150 Ω. Cette hypothèse ne correspond pas à une simple commande OE. OE inhibe les sorties, sans garantie de suppression du maintien côté A. En défaut de 1 Ω sans diode, même une libération immédiate laisse la capacité de ligne dépasser DOVDD + 1 V après 1,83 µs dans le cas k. Ce risque concerne aussi une liaison directe à haute impédance.

En arrêt ordonné, inhiber la capture, imposer RESETB, arrêter XCLK, couper le cœur, puis l’analogique et enfin DOVDD selon H85. Vérifier en essais la décroissance des broches. Si VCCA ou VCCB est à zéro, TI spécifie l’isolement et jusqu’à ±5 µA par broche dans ses conditions. Cela ne couvre ni les rampes intermédiaires ni les quatre commandes hors traducteur. Répéter H87 dans les deux sens. Le pilote de CYCLOPE_GEN3_ESP32CAMSW doit invalider toute trame interrompue et attendre une nouvelle synchronisation. Aucune fermeture AMDEC sur ces seuls calculs.

## 4. Réduction des poses

|Option ajoutée au témoin H60|Poses ajoutées|Total projeté|Cour des composants ajoutés|Prix indicatif USD|
|---|---:|---:|---:|---:|
|AVCH DGG et découplage, sans série|6|120|131,95 mm²|1,57 à 2,26|
|Même circuit et onze 22 Ω|17|131|151,18 mm²|1,57 à 2,28|
|Même circuit et trois réseaux de 22 Ω|9|123|146,95 mm²|1,57 à 2,28|

H60 compte 114 poses. Le chiffrage inclut quatre 100 nF et le rappel OE, hors commande de sécurité à allouer. Le montage H86 à onze résistances occupe 106,22 mm² avant éventuelle polarisation des entrées. Le maintien intégré AVCH évite d’étudier onze rappels mais ne réduit pas la surface par rapport à ce témoin. Les [réseaux UNI-ROYAL C25499](https://jlcpcb.com/partdetail/C25499) économisent huit poses et 4,23 mm². La [fiche 4D02](https://datasheet.lcsc.com/datasheet/pdf/27ea7f29d169b3fd0e42802e546ced43.pdf) décrit quatre éléments indépendants, 0402 × 4, 2 × 1 mm, pas 0,5 mm. Garder la douzième résistance libre et XCLK près de sa propre porte.

[264 observations de couplage](couplage.csv) sur trois groupes, avec PCLK à une extrémité. [Synthèse](synthese.csv) au cas rapide, 20,9 et 23,1 Ω, capacités mutuelles **supposées** de 0,1 et 0,5 pF entre sorties adjacentes. Six motifs couvrent des fronts opposés et des voisins immobiles hauts ou bas. Pic de perturbation de 181,24 mV sur voie immobile, dernier franchissement à 0,935 ns, aucune alerte dans le modèle. Vérifier sur carte les couplages réels et l’inductance commune. Les résistances groupées limitent le réglage individuel.

[Coupon DGG](drc.csv) selon le dessin DGG0048A de TI, aucune erreur à 0,15 ou 0,20 mm. [Coupon réseau](drc-reseau.csv) sur empreinte KiCad générique convexe, zéro écart à 0,15 mm, quatre à 0,20 mm. Vérifier les pastilles et règles de fabrication avant adoption. [Témoin KiCad](kicad.csv) avec dix erreurs ERC connues, DRC et parité sans erreur. Aucune modification du produit.

## 5. Reproduction

Sur copie, exécuter `python3 adaptation.py sn74avch16t245.ibs` avec le fichier extrait de SCEM452 puis `python3 drive.py` et `python3 reseaux.py`. Lancer avchH89, driveH89, defautH89 et reseauxH89 sous LTspice 26.2.1. Lire les RAW binaires avec `python3 courbes.py DOSSIER_RAW`, la même commande suivie de `drive`, puis `python3 defaut.py DOSSIER_RAW` et `python3 couplage.py DOSSIER_RAW`. Rejouer les coupons par `/usr/bin/python3 empreinte.py` puis le témoin par `python3 ../80-reprise/kcontrole.py`. Vérifier les exports par `python3 -B controle.py`.
