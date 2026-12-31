# H30 · Arrêt anticipé des trois alimentations caméra

**Décision de revue — écarter le condensateur de maintien sur EN du TPS63802.** Les simulations montrent un intérêt à couper les alimentations de la caméra avant le 3,3 V. Un condensateur placé directement sur EN conserve aussi l’autorisation de marche après la perte de SYS. Ce comportement compromet l’exigence d’arrêt sans réveil. Aucun changement de la carte produit.

[Schéma d’essai](Arret.pdf) · [Résultats](bilan.txt) · [Calcul des coins](dimension.txt) · [AMDEC](AMDEC.csv) · [Nomenclature locale](nomenclature.csv) · [Injections H29](../29-isolation/README.md)

## 1. Durée de maintien utile

Le [TLV755P](https://www.ti.com/lit/ds/symlink/tlv755p.pdf), §§6.3.2 et 6.4.3, décharge sa sortie par 120 Ω typiques lorsque EN est bas et que sa tension d’entrée reste suffisante. À faible charge, le temps de décharge estimé suit t = R × C × ln(Vinitiale / Vfinale). Avec 10,1 µF et 120 Ω, passer de 2,8 V à 0,1 V prend environ 4,04 ms. La cible de 0,1 V est un critère d’étude. La résistance typique ne constitue pas un maximum.

[36 transitoires avec modèles TI](coord.csv), 1 à 10 µF par sortie, 100 nF côté module, chemin de 80 mΩ, charges faibles de 20 µA ou actives de 6, 28 et 64 mA. Alimentation imposée de 3,3 V, chute en 200 µs sauf dernier cas. Une fois à zéro, la source remonte après une milliseconde. L’inhibition est imposée à 7 ms, indépendamment de la demande du processeur. Les trois LDO démarrent aux instants de H15, sans lancement du flux réel.

|Ordre donné|DOVDD maximal au début de la chute|Excès maximal au connecteur sur VIN|Cœur revenu au-dessus de 1,425 V à 19,9 ms|
|---|---:|---:|---:|
|Demandes maintenues, aucune inhibition|2,812 V|0,964 V|6/6|
|Inhibition avec 1 µs d’avance|2,810 V|2,381 V|0/6|
|900 µs|1,337 V|1,133 V|0/6|
|4 ms|0,103 V|0,087 V|0/6|
|10 ms|0,00071 V|0,00049 V|0/6|
|1 µs d’avance, chute locale en 2 µs|2,810 V|2,798 V|0/6|

Le retour du cœur indique une remise sous tension. Il ne prouve pas une reprise d’image. Une simple inhibition immédiate peut aggraver le différentiel inverse. Le modèle du banc force la désactivation même quand le 3,3 V est invalide. Les protections physiques ne sont donc pas démontrées.

### Mesure aux broches des régulateurs

[16 contre-essais](local.csv), charge faible, capacité locale 1 ou 10 µF, chute de 2 ou 200 µs. Les nœuds locaux de sortie sont exposés dans les sous-circuits de test sans changer le modèle constructeur. La limite absolue de VOUT est VIN + 0,3 V. Les valeurs au-delà servent uniquement à détecter un risque.

|Commande avant perte du 3,3 V|Excès local maximal de DOVDD sur VIN|
|---|---:|
|Trois ordres à −4 ms|102 mV|
|Trois ordres à −10 ms|0,55 mV|
|Cœur à −10 ms, analogique à −7 ms, E/S à −4 ms|102 mV|
|Même anticipation de 10 ms pour le cœur et l’analogique, EN_IO bloqué haut|2,051 V|

Respecter la séquence logicielle de [H14](../14-camera/README.md) en arrêt normal. La troisième ligne est une expérience de sensibilité. Elle ne modifie aucun délai prescrit. L’inhibition simultanée de secours ne prouve ni l’ordre réel des rails ni le maintien de RESETB. Vérifier les quinze lignes de H29 séparément. Les deux bancs TI ne comportent pas les clamps d’entrée ESP ou caméra.

## 2. Pourquoi le maintien RC échoue

Le diviseur H27 comprend R89 de 160 kΩ depuis PILOTE et R85 de 137 kΩ vers la masse. C302 relie EN à la masse. Les seuils de la [fiche TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf) vont de 1,07 à 1,13 V en montée et de 0,97 à 1,03 V en descente. Le niveau bas garanti est 0,4 V. [96 simulations LTspice](maintien.csv) et [768 calculs indépendants](dimension.csv) explorent alimentation de 3,16 ou 4,8 V aux extrêmes, résistances à 1 %, fuite de ±1 µA et capacité de 60 à 120 % du nominal. Les calculs incluent une impédance de source de 0 ou 250 Ω et des pertes de sortie de 0 ou 100 mV. Pas de garantie de capacité effective.

|C302|Délai maximal calculé au démarrage|Maintien calculé après régime établi|Capacité caméra totale admissible par voie dans le stress retenu|
|---|---:|---:|---:|
|100 nF|17,59 ms|1,04 à 8,40 ms|1,16 µF|
|470 nF|82,68 ms|4,87 à 39,47 ms|5,92 µF|
|1 µF|175,92 ms|10,37 à 83,98 ms|12,73 µF|

Dernière colonne avec 240 Ω hypothétiques, 2,884 V initiaux, cible 0,1 V et réserve de 100 µs. Le calcul suppose C302 complètement chargé. Une coupure peu après le démarrage ou un court-circuit local ne laisse pas ce délai. La charge transitoire de PILOTE sort aussi du bilan continu H27, à requalifier.

**Contre-exemple décisif.** [160 tests de reprise](reprise.csv). SYS s’effondre en 1 µs puis revient sans nouvelle demande après 0,1 à 200 ms. PILOTE est supposé suivre SYS sous 2 V et rester ensuite à 0,1 V. À 1,2 µF, maximum EN pendant le retour de 2,03 V après 10 ms et 1,32 V après 50 ms. À 100 pF parasites, le maximum reste de 0,234 V sur la même grille. Le modèle teste l’entrée EN et ne prédit pas la durée réelle du redémarrage du convertisseur. L’autorisation parasite suffit à rejeter cette topologie.

[288 essais du verrou](verrou.csv) reprennent H27, avec hystérésis 1,13/0,97 V et quatre capacités effectives. Aucun départ avant commande. Aucun départ avec bouton initialement coincé sur les 24 cas de la scène 9. Arrêts logiciel et tardif observés dans les scènes 7 et 4. Le défaut précoce reste masqué 24 fois sur 24 en scène 2 et 8 fois sur 24 en scène 3. La scène 10 simule une hausse de SYS pendant la marche, elle ne valide pas la charge USB seule. La variable caméra représente une permission logique. Ces essais excluent les régulateurs réels et leur interaction avec le verrou.

## 3. Inhibition matérielle des trois EN

Les demandes sur GPIO39, 41 et 42 gardent leurs rappels bas de 10 kΩ. Trois portes ET ajoutent une permission commune VALID. U83.8 fournit INH, haut à l’arrêt. Q301 inverse INH dans le domaine 3,3 V avec R302 de 10 kΩ. R301 de 1 kΩ limite le courant de grille. Le quatrième canal reste inutilisé, entrées à la masse. Aucun des quatre drains ouverts de H16 ne reçoit de rappel au 3,3 V.

- [SN74LVC08A](https://www.ti.com/lit/ds/symlink/sn74lvc08a.pdf) accepterait directement PILOTE jusqu’à 5,5 V. La transition d’entrée est limitée à 8 ns/V. Au reset, le rappel de 10 kΩ et une capacité de 5 ou 25 pF donnent entre 37,7 et 190,3 ns/V de 2 à 0,8 V. Écarter cette connexion.
- [SN74HCS08](https://www.ti.com/lit/ds/symlink/sn74hcs08.pdf), entrées de Schmitt et boîtier BQA0014A. V33 doit rester dans son domaine de fonctionnement. Les seuils du banc, 25 et 70 % du rail, sont hypothétiques. La table de seuils fournit des points à 2, 4,5 et 6 V. Vérifier les marges à 3,3 V, le comportement sous 2 V et le courant disponible sur U83.
- [72 essais sans résistance de grille](inhibition.csv) puis [72 essais avec 1 kΩ](grille.csv). Voie représentative avec trois charges d’entrée agrégées. Le modèle de MOS de H24 et une source de 50 ou 250 Ω donnent un pic estimé de 80,2 mA sans limitation, réduit à 4,39 mA au plus avec R301. Estimation de sensibilité, hors modèle de sortie constructeur. Dans le cas nominal, EN actif dépasse 3,13 V et tombe sous 0,3 V dans la fenêtre commençant 5 µs après inhibition.
- Défauts 1 à 8 respectivement, rappel VALID ouvert, court à la masse, pont de 100 Ω vers V33, reset, carte vierge, commande de grille ouverte, rappel GPIO absent avec fuite, pont de 50 Ω sur EN. La commande de grille ouverte laisse EN à 3,46 V au pire. Le pont sur EN laisse 2,31 V. Le cas 7 garde le pilote actif durant la demande et ne couvre pas le défaut combiné avec une sortie flottante. Ces défauts restent ouverts.

## 4. Coût et intégration

[Catalogue](catalogue.csv), [occupation](occupation.csv). Six poses supplémentaires par rapport à Ac mixte H28 et un code supplémentaire, [C5217078](https://jlcpcb.com/partdetail/C5217078), 143 pièces observées. Variante automobile C4470281 plus chère, à requalifier. Q301 reprend le BSS806N de H28. Les quatre passifs supplémentaires sont des 0402 déjà comptés comme références. Total projeté 51 codes et 116 pièces, supplément indicatif de 0,20 à 0,45 USD hors assemblage et 34,53 mm² de rectangles. Le courant de R302 à l’arrêt avec V33 encore présent vaut environ 330 µA, puis s’annule avec V33. En marche il dépend des fuites. Bilan d’autonomie non validé.

[ERC](erc.rpt), [DRC](drc.rpt), [DRC à 0,20 mm](drc-020.rpt). KiCad 9, quatre couches, onze composants dont cinq repris. Zéro message ERC, zéro violation géométrique ou de parité. Les 22 liaisons physiques restent à router. La projection partielle ne vérifie ni collisions dans le boîtier, ni PCBA, ni la carte complète. Aucun nouveau routage.

**Suite recommandée.** Distinguer une demande d’arrêt anticipée d’une autorisation de marche mémorisée. Conserver une remise à zéro prioritaire de cette autorisation sur perte SYS et bloquer toute nouvelle séquence jusqu’au relâchement puis nouvel appui. Tester séparément la chute locale de V33, le bouton coincé et la charge seule. L’arrêt normal doit toujours bloquer MCLK, imposer RESETB et commander le cœur, l’analogique puis les E/S avant la coupure de la source.

## Reproduction

1. Reprendre la préparation des deux modèles TLV755P TI SBVM820 et SBVM828 de [H15](../15-ldo/README.md). Exécuter python3 banc.py pour reconstruire les bancs coord, local et verrou. Les quatre autres fichiers .cir sont autonomes. Exécuter les sept fichiers sous LTspice 26.2.1 en mode -b, puis rapatrier les journaux avec chemins normalisés.
2. Exécuter python3 controle.py et python3 dimension.py. Les fichiers de synthèse sont bilan.txt et dimension.txt. 740 exécutions LTspice sur des bancs distincts et partiellement redondants. Seuls coord et local utilisent les modèles constructeur de régulateurs. Aucun essai physique.
3. Exécuter python3 kicad.py, python3 schema.py et python3 placement.py avec pcbnew. Les bibliothèques et le volume indicatif BQA proviennent de H27. Les références et les positions sont limitées à l’essai.
