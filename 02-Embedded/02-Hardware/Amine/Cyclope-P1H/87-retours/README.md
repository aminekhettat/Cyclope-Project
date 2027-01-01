# H87 · Peut-on conserver les onze lignes directes ?

**Décision.** Conserver la consigne de 3,3 V et les alimentations caméra H85. La liaison directe reste le premier essai, sans autorisation de routage. Abaisser la consigne seule ne garantit ni la réception ni la protection électrique. L’essai le plus discriminant consiste à mesurer la libération des sorties et des quatre commandes lorsque V33 s’effondre.

[Exigences](exigences.md) · [AMDEC](AMDEC.csv) · [Plage de fonctionnement](fenetre.csv) · [LTspice](verification.csv) · [Contre-calcul](dynamique.csv) · [Décharge](decharge.csv)

## 1. Réception sous tension

Le [WROOM, caractéristiques DC](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) demande VDD entre 3,0 et 3,6 V et VIH ≥ 0,75 VDD. La [fiche OV3660, tableau 8-4](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/OV3660_datasheet.pdf) donne 1,62 V à DOVDD de 1,8 V. À 2,8 V, le rapport f entre niveau haut et DOVDD reste à obtenir sous charge. Le bas est modélisé à (1 − f) × DOVDD.

Les 96 cas sans contact dégradé de [H64](../64-masses-nappe/README.md) comprennent 31 cas hors plage d’alimentation. Sur les 65 restants, [H65](../65-interface-dvp/marges.csv) tient compte de la masse locale de la nappe. Pour f = 95 %, le pire haut manque de 23,8 mV au plafond projet de 3,465 V. Le bas garde 598 mV de marge. Le calcul suivant cherche si une simple translation de la courbe du convertisseur suffit.

|f hypothétique|Réserve visée|Plafond V33|Largeur possible de réglage|
|---|---:|---:|---:|
|90 %|0 mV|3,253 V|déficit de 102 mV|
|95 %|0 mV|3,433 V|78,2 mV|
|95 %|50 mV|3,367 V|11,5 mV|
|95 %|100 mV|3,300 V|déficit de 55,2 mV|

La largeur vaut plafond − 3 V − excursion de [H07](../07-conversion/extremesH07.csv) en charge, de 3,09435 à 3,44948 V. À 95 % et 50 mV, il faudrait abaisser de 82,9 à 94,4 mV en supposant les transitoires inchangés. Sur les 96 cas, la fenêtre disparaît. Les réserves de 50 et 100 mV sont des sensibilités. Les tolérances supplémentaires, le démarrage, la forme réelle après changement de pont et la surveillance du rail restent à vérifier. Aucun réglage proposé. Ne pas augmenter DOVDD à 2,9 V au vu des dépassements H64.

## 2. Perte de source pendant une image

[perteH87.cir](perteH87.cir) fait décroître V33 depuis 3,3 V sur 16 ou 44 µF et 33, 6 ou 1 Ω. Le dernier cas représente un défaut résistif. Une impédance plus faible réduirait le délai. DOVDD vaut 2,716 ou 2,884 V. Inhibition après 0, 10 ou 100 µs. Les onze sorties hautes sont libérées instantanément à cette échéance. DOVDD décroît alors avec une constante de 150 µs. Chaque chemin vidéo a 100 Ω et chaque commande 1,55 kΩ. La conduction débute à un écart supposé de 0,3 V.

Quatre circuits indépendants représentent la liaison directe, la vidéo isolée avec quatre puis deux rappels encore raccordés, et l’isolement total. Deux rappels illustrent la situation où seuls SDA et SCL restent raccordés. Aucun modèle de protection interne constructeur disponible dans ce banc. Les sources idéales surestiment potentiellement les courants. Ces résultats servent à comparer les protections. Les courants admissibles restent inconnus.

|Cas à 2,884 V et 16 µF|Passage à 3 V|Début possible de retour si DOVDD reste haut|Pic cumulé estimé|
|---|---:|---:|---:|
|33 Ω, action à 100 µs|50,32 µs|129,14 µs|0 dans ce modèle|
|6 Ω, action à 100 µs|9,15 µs|23,48 µs|127,95 mA|
|1 Ω, action à 10 µs|1,525 µs|3,913 µs|90,08 mA|
|1 Ω, action immédiate|1,525 µs|3,913 µs|4,23 mA par les commandes réunies|

Le temps de franchissement sans injection est RC × ln(3,3 / seuil). Pour 1 Ω et 16 µF, une détection idéale à 3,17 V laisse 3,27 µs avant le seuil d’injection et seulement 0,88 µs avant 3 V. Un firmware ne peut être retenu comme seule protection. Un faible écart de tension peut masquer un courant important sous faible impédance.

À inhibition immédiate, la décharge exponentielle de DOVDD doit maintenir DOVDD(t) − V33(t) sous le seuil supposé à tout instant. Le calcul cherche le maximum à la commutation puis au point de dérivée nulle. Avec 1 Ω, 16 µF et seuil de 0,3 V, il faut une constante au plus égale à 23,41 µs, soit au moins 123 mA initiaux sous 2,884 V pour 1 µF. À 0,2 V, cette limite descend à 21,27 µs. Une décharge aussi rapide peut inverser l’ordre des rails exigé en [H85](../85-ov3660/README.md). Ne pas la mettre en œuvre sans contrôle du cœur et de l’analogique.

## 3. Allocation et critères avant schéma

* CYCLOPE_GEN3_HW. Vérifier les chemins RESETB et PWDN de H60 puis SDA et SCL séparément. Évaluer une coupure indépendante du logiciel. Si la vidéo est isolée, mesurer encore les commandes. Exiger le courant autorisé par entrée et au total, les délais de désactivation et l’état pendant les rampes.
* Intégration mécanique. Garder l’accès J2 et une fixation permettant une mesure différentielle au capteur sur gabarit externe. Aucun ajout de carte au produit.
* CYCLOPE_GEN3_ESP32CAMSW. Refuser toute capture si les mesures sont absentes ou périmées, sauvegarder la cause après stabilisation et ne pas redémarrer fonctionnellement après défaut. Les essais de panne doivent inclure le microcontrôleur bloqué.
* Banc à énergie limitée. Relever simultanément V33, DOVDD, DGND, RUN, PCLK et courants. Vérifier la libération sur mire alternée puis sorties hautes, les deux sens d’alimentation et le cas de nappe débranchée. Conserver les protections H85. Aucun changement de BOM ou KiCad.

## 4. Reproduction et contrôle numérique

Lancer les deux .cir sous LTspice 26.2.1, puis `python3 dynamique.py` avec NumPy et `python3 -B controle.py`. Les fichiers .log fournis permettent de rejouer le contrôle hors simulateur. Le calcul indépendant au point milieu compare des pas de 50 et 25 ns. Écart de pic de courant inférieur à 0,151 mA. Les courants et charges du tableau dynamique proviennent de cette intégration. LTspice vérifie les temps et les écarts de tension au témoin isolé.

Sur 36 cas, écart temporel maximal 0,365 ns. Une discontinuité idéale donne jusqu’à 0,584 mV de différence sur la tension. [Rejeu des dix cas concernés](front.csv) avec inhibition linéaire en 1 ns et point de calcul imposé, écart maximal 0,0036 mV. L’accord porte sur le modèle électrique simplifié.
