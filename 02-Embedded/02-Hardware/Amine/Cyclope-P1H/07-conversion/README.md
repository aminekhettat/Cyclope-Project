# H07 · Conversion 3,3 V commune aux trois architectures

**Décision en étude.** Conserver le TPS63802 sur SYS. Tester en priorité le pont 56 kΩ et 10 kΩ à 0,1 % côté bas. Garder les condensateurs et les protections tant que la capacité effective et les transitoires ne sont pas établis. La caméra doit avoir sa propre preuve de validité des alimentations. Les essais montrent qu’une sortie 3,3 V correcte peut masquer la perte de régulation sur un autre rail.

[Graphique](pointe.svg) · [Résultats](resultats.txt) · [BOM du bloc](conversion.csv) · [CAO sur copie](Conversion.blend) · [Analyse des risques](AMDEC.csv)

## 1. Essais de charge et de relâchement

![Enveloppes de tension au module et à l’entrée du convertisseur](pointe.svg)

Le modèle à commutation [TI adapté en P1F](../../Cyclope-P1F/Complement/TPS63802_TRANS.LIB) est repris à l’identique. SHA-256 `451d9f1371068a6100666a1a80d32989ecd7073823b96e9a96cc998e4f9eb7df`. Adaptation de XNOR déjà signalée en P1F. LTspice 26.2.1 signale un coefficient d’émission de diode faible. Cette alerte numérique limite la confiance. Essais à 27 °C. La charge agrégée du [budget P1F](../../Cyclope-P1F/Complement/Budget.csv) passe de 65 à 858 mA en 5 µs, reste 100 µs, puis redescend en 5 µs. Elle représente un stress commun, sans prétendre reproduire le courant réel du capteur ou du processeur. EN est imposé indépendamment du logiciel. MODE est bas.

L’[essai de référence](fabricantH07.log) à 3,32 V, source de 190 mΩ, L = 470 nH, C de sortie = 24 µF, rappel PG de 10 kΩ et pont initial donne 3,225 à 3,431 V au convertisseur et 1,676 A crête. Les trois [essais complémentaires](extremesH07.csv) rétablissent le rappel PG de 100 kΩ des témoins, utilisent L = 376 nH, 80 mΩ de distribution et 4 µF au module. Le pont 56 kΩ et 10 kΩ est au coin bas pour les deux premiers, haut pour le dernier. Le VFB interne du macromodèle n’est pas balayé.

|Cas|Source, impédance et capacité locale de sortie|VIN min|ESP min|ESP max au retrait|Pic L1|Rapport de puissance|
|---|---|---:|---:|---:|---:|---:|
|0 · R et A|3,32 V, 520 mΩ, 12 µF|2,687 V|3,094 V|3,449 V|2,105 A|90,2 %|
|1 · B|3,32 V, 485 mΩ, 12 µF|2,739 V|3,097 V|3,442 V|2,062 A|90,6 %|
|2 · source haute commune|4,40 V, 120 mΩ, 24 µF|4,271 V|3,103 V|3,431 V|2,182 A|94,0 %|

Le pack résistif reprend 400 mΩ plus 70 mΩ communs et 50 ou 15 mΩ du chemin d’alimentation H06. Les chargeurs sont représentés par une source et une résistance. La différence de quelques millivolts ne classe pas leur dynamique. Le rapport est calculé entre 625 et 675 µs, puissance reçue au module divisée par celle fournie côté VIN après la résistance source. Le stockage d’énergie, la distribution et les modèles empêchent d’assimiler ce rapport à une courbe de rendement garantie. Le pic positif de 2,182 A impose 2,619 A avec la marge de 20 % de TI. Le [calcul de sensibilité](bobine.csv) sur 360 cas en élévation de tension atteint 2,698 A avec marge. Les modèles ne couvrent pas la saturation en défaut ou en court-circuit.

### Propagation jusqu’à la caméra

Pour le cas 0, l’entrée reste sous 2,807 V pendant 91,17 µs cumulées et PG ne tombe pas sous 3,148 V pendant la pointe. Le banc [avddH07](avddH07.csv) rejoue les minima par µs des [formes d’onde](formes.csv), avec 28 mA, résistance série de 0,25 Ω, consigne 2,716 ou 2,8 V, capacité effective de 1 à 4,7 µF et deux hypothèses de courant inverse. Chaque pas calcule quatre chemins en parallèle. Le seuil de 2,6 V vient du [tableau 8-3 de l’OV3660](https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/res/OV3660_datasheet.pdf).

- Pour 200 mV de chute hypothétique, les douze cas de la source 0 passent sous 2,6 V, jusqu’à 93,38 µs. Même résultat pour les douze cas de la source 1, jusqu’à 88,92 µs. Avec 50 mV de chute, aucune défaillance dans cette grille.
- La source 2 et le rejeu du 3,3 V du module du cas 0 restent au-dessus de 2,709 V ou à cette valeur dans les 48 configurations chacun. L’essai utilise les tensions enregistrées sans réinjecter la charge additionnelle. Il s’agit d’un premier filtre. En B et R, étudier les LDO caméra après le buck-boost, inhibés au repos. En A, ne pas connecter directement ALDOIN au 3,3 V sans vérifier la tolérance de la broche 17 hors alimentation, les retours, ALDO4 et le profil usine. Sur le témoin P1E, ALDOIN est sur VSYS.

## 2. Pont, découplage et bobine

Les [72 cas continus](pontH07.csv) croisent la référence à ±1 %, les résistances et une fuite de −100, +5 et +100 nA. Le signe négatif est un essai de sensibilité. La précision PWM de la [fiche TI](https://www.ti.com/lit/ds/symlink/tps63802.pdf) ne garantit pas les excursions PFM. Sur les témoins, les mêmes 14 placements et 8 codes comprennent U3, L1, R9 à R11, C5 à C11 et le découplage local C21 et C22. Ce périmètre exclut le verrou, le superviseur et les protections de source.

|Pont haut / bas|V33 calculé|Courant du pont en marche|Codes / pièces sur P1E après ce seul changement|Prix bloc USD|
|---|---:|---:|---:|---:|
|511 kΩ 1 % / 91 kΩ 0,1 % implanté|3,193–3,424 V|5,3–5,7 µA|34 / 84|0,768–1,300|
|56 kΩ 1 % / 10 kΩ 0,1 % proposé|3,231–3,370 V|49,4–50,7 µA|33 / 84|0,765–1,296|
|56 kΩ 1 % / 10 kΩ 1 % alternatif|3,207–3,396 V|48,9–51,1 µA|33 / 84|0,753–1,275|

Le [56 kΩ C25796](https://jlcpcb.com/partdetail/C25796) et le [10 kΩ C190095](../02-axp/catalogue.csv) déjà utilisé ailleurs dans P1E enlèvent une référence nette. À 3,3 V, le surcroît nominal pendant deux heures vaut 0,089 mAh sur ce rail. Hors tension, il dépend de la décharge effective. Aucune économie de placement à ce stade. Ne pas étendre le chiffre de 33 références à la nomenclature complète de A ou B.

Le [modèle simplifié de fronts](frontH07.csv) impose une réponse de courant du premier ordre, une restauration sur 30 µs, 15 mΩ d’ESR et 80 mΩ vers l’ESP. Il sert à explorer le retard de régulation. Sur 48 cas par pont, 31, 34 puis 33 restent dans 3,0 à 3,6 V. À 6 µs de constante de réponse, les minima communs testés sont respectivement 36, 24 et 24 µF. À 10 µs ils passent à 48, 36 et 36 µF. La fiche §8.3 impose au moins 4 µF effectifs à l’entrée et 7 µF à la sortie pour 3,3 V. Les 3 × 22 µF nominaux de C9 à C11 ne garantissent pas la capacité sous polarisation. Obtenir courbes sous tension et dispersion thermique avant suppression d’un condensateur.

L1 C882980 est annoncée à 470 nH ±20 %, DCR 40 mΩ. La limite basse de 376 nH ne laisse que 6 nH au-dessus des 370 nH effectifs demandés. [Newark](https://www.newark.com/murata/dfe201610p-r47m-p2/inductor-0-47uh-20-3-6a-shld-0806/dp/81Y6027) indique 3,6 A de saturation. Vérifier la courbe Murata à chaud et le critère de perte d’inductance. Le tableau 10-2 TI propose DFE201612E, 5,5 A et 26 mΩ, à qualifier chez JLCPCB avec sa hauteur de 1,2 mm. Le plafond de limitation du circuit peut atteindre 5,75 A en élévation. Les crêtes de fonctionnement seules ne couvrent pas le défaut.

## 3. Arrêt et reset du module

Le [banc de 60 chutes](resetH07.csv) impose une descente linéaire de 3,3 à 2,7 V sur 20 µs à 10 ms. Un drain simplifié de 400 Ω limité à 1 mA décharge CHIP_PU avec rappel de 10 kΩ. La marge est le temps entre CHIP_PU sous 25 % de VDD et VDD sous 3 V. Une marge négative signifie une réaction trop tardive. Le [processeur](https://www.espressif.com/sites/default/files/documentation/esp32-s3_datasheet_en.pdf) impose aussi 50 µs de reset et 50 µs de stabilité avant activation.

- PG typique à 2,97 V puis 14 µs de délai arrive trop tard dans les 15 cas. La broche à drain ouvert seule ne prouve pas la validité du rail.
- Avec les seuils de 3,024 et 3,116 V du [TPS3808G33](https://www.ti.com/lit/ds/symlink/tps3808.pdf), et un délai d’étude de 20 µs, maintenir 1 µF sur CHIP_PU échoue dans les dix cas correspondants. Le superviseur historique surveillait SYS. Le test suppose un capteur au point de charge.
- Une cible de 3,17 V, 2 µs de délai et 100 pF réussit le franchissement dans les cinq pentes. Aucun composant n’est validé par cette cible. Le creux de 3,094 V observé déclencherait potentiellement une coupure intempestive. Il faut donc restaurer la marge dynamique avant de fixer le seuil, garder une temporisation de libération distincte et tester les microcoupures. La commande EN doit rester bloquée après défaut même si l’UVLO interne se réarme.

## 4. Contrôles sur copies

Le [contrôle pcbnew](inspection.txt) compare les dix broches U3, les [pistes](pistes.csv) et [distances aux condensateurs](decouplage.csv). P1E utilise quatre couches, le témoin R historique huit, exclu de la cible. LX1 et LX2 parcourent environ 2 mm sans via, largeur 0,26 mm. L’écart projeté minimal entre pistes LX et FB vaut 1,505 mm en P1E. Les distances entre centres ne mesurent pas la boucle réelle. Rapprocher les condensateurs de puissance et leurs retours, conserver une masse continue et séparer le retour analogique du trajet commuté jusqu’au voisinage des broches GND. Recalculer les largeurs et les vias sur le futur placement.

Sur copie temporaire P1E, [symbole](Dessins/U3_unit1.svg) et [empreinte](Dessins/DLA0010A.svg) correspondent aux dix positions du plan TI DLA0010A. Rayons des coins 0,0375 mm au lieu des 0,05 mm indicatifs. Vérifier pochoir et règles PCBA avant approbation. U3 n’avait pas de modèle et le STEP référencé de L1 est absent de la bibliothèque système. [Deux gabarits locaux](volumes.txt) sont associés et exportés en VRML. [DRC et parité](drc.rpt) sans erreur. Les [dix erreurs ERC](erc.rpt) sur U1 restent ouvertes. Ni les variantes complètes ni un nouveau routage ne sont réalisés.

La [copie Blender](Conversion.blend) replace douze volumes P1E selon KiCad, en conservant les autres objets de la scène RFQ. Écarts X/Z de +3,91/−5 mm pour U3 et +2,55/−5,02 mm pour L1. Avec 0,1 mm de brasure supposée, [jeu](Integration-jeux.csv) vers plaque de 3,2 mm pour les deux. Aucune interface thermique directe modélisée. Les passifs ont des volumes d’étude majorés. C10 touche le volume simplifié U1, à reprendre avec la position et la taille réelles du PMIC. Le résultat ne valide pas toute la carte. Empreintes des originaux Blender inchangées.

## Reproduction

Utiliser KiCad 9.0.8, Python avec pcbnew, Shapely et NumPy, Blender 5 et LTspice 26.2.1. Lancer `python3 -B inspecter.py`, `bash verifier.sh`, `bash integrer.sh` et `python3 -B bom.py`. Les scripts CAO travaillent sur copies et réécrivent les seuls résultats de ce dossier. Le catalogue est archivé. Le script catalogue.py peut relire un cache JLCPCB passé en argument.

Copier dans un répertoire temporaire TPS63802_TRANS.LIB du lot P1F Complement et les six .cir. Simuler en batch fabricantH07, extremesH07, frontH07, pontH07 et resetH07. Rapatrier les .log, extraire le .raw extremesH07 via `python3 courbes.py chemin_du_raw`. Régénérer avddH07.cir avec `python3 avdd.py`, simuler puis rapatrier le dernier journal et lancer `python3 -B lire.py`. Les fichiers .raw sont transitoires. Les 328 exécutions LTspice et les calculs ne remplacent pas les mesures sur prototype.
