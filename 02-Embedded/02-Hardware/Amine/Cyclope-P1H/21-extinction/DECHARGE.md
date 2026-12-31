# H21 · Décharge et conditions de réarmement

**Point de décision.** La sortie PG seule ne suffit pas en perte de SYS. Le changement de pont peut abaisser la tension résiduelle sans ajouter de pose. Il ne garantit pas le redémarrage rapide avec un simple RC sur CHIP_PU. Conserver un reset indépendant dans le périmètre à étudier. Aucune modification du témoin.

[216 essais de coupure](perteH21.csv) · [90 essais du reset](bilan_reset.txt) · [6 912 calculs de reprise](bilan_sequence.txt) · [BOM et prix](cout.csv) · [KiCad](kicad.csv)

## Variantes électriques

R9 relie V33 à FB, R10 relie FB à la masse, R11 relie V33 à PG. [TI TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf) §9.3 et table 9-1, arrêt avec séparation de charge. La sortie PG à drain ouvert est basse avec EN bas et VIN au-dessus de UVLO_F. Sa capacité de 1 mA sous VOL de 0,40 V ne démontre ni une résistance fixe de 50 Ω, ni une décharge indépendante de VIN. Avec 4,7 kΩ −1 % et 3,60 V, le courant extérieur maximal calculé est de 774 µA. Vérifier les autres charges et rappels sur U4.33. Le courant de 600 nA utilisé dans les bancs reprend le point TI à VIN 3,6 V et VOUT 3,3 V. L’extrapolation pendant la chute reste une hypothèse.

|Mode|Modification par rapport à H07|Comportement projeté|
|---|---|---|
|0|56 kΩ / 10 kΩ, R11 100 kΩ|Référence H07, distincte du pont historique P1E|
|1|R11 4,7 kΩ|Charge accrue de PG uniquement quand il tire bas|
|2|Mode 1 et interrupteur de décharge de 5 Ω avec résistance série 1 kΩ|Commande théorique par la broche 8 de U82, complément de MEM. Aucune référence choisie|
|3|Mode 1 et résistance fixe 10 kΩ vers GND|330 µA de plus en marche|
|4|Mode 1 et résistance fixe 1 kΩ vers GND|3,30 mA de plus en marche|
|5|Mode 1 et pont 5,6 kΩ / 1 kΩ|Environ 450 µA de plus en marche, sans nouvelle pose|

[LTspice, perte de source](perteH21.cir). Départ à 3,60 V, aucun courant utile, C33 de 20, 44 ou 88 µF représente la somme effective de capacités sur V33, et non le repère physique C33 de P1E. C12 à 1,20 µF, R14 à 10,1 kΩ. Trois hypothèses de PG, résistance de 50 Ω, conduction au-dessus de 0,40 V ou circuit ouvert. Le mode 2 présume un arrêt ordinaire et perd sa commande dans le cas ouvert. Quatre sources de retour agrégées 0,6 / 10,6 / 30 / 200 µA, plafonnées au voisinage de 3,60 V. Ne pas traiter ces valeurs comme des limites constructeur.

Les critères de tri proposés sont V33 et CHIP_PU sous 0,30 V à 2 s et V33 sous 0,10 V à 10 s. Ces objectifs facilitent la comparaison. Ils ne constituent pas une exigence de l’ESP ou une garantie de non-réveil. Le pic CHIP_PU au-dessus de V33 est mesuré sans diode de protection. Un dépassement de 0,30 V déclenche une revue de l’injection. Cette alerte est indépendante de la colonne tri.

|Mode|Tri avec injection ≤10,6 µA|V33 max à 2 s|V33 max à 10 s|Excès CHIP_PU max|
|---|---:|---:|---:|---:|
|0|0/18|2,765|1,241|0,048|
|1|8/18|2,765|1,241|0,343|
|2|12/18|2,765|1,241|1,108|
|3|17/18|0,365|0,093|0,458|
|4|18/18|0,011|0,011|1,111|
|5|18/18|0,192|0,071|0,496|

À 200 µA, le mode 5 atteint encore 1,33 V à 10 s. Un retour par la caméra peut dépasser largement ce banc [H17](../17-coupure/README.md). Localiser et couper le retour à sa source reste indispensable. Aucun condensateur ou pont ne garantit une extinction sur sortie activement pilotée.

## Extinction suivie d’une remise en marche

Le [calcul indépendant](reprise.py) résout deux équations, C × dV/dt = I − V/R − (V−E)/R14 et C12 × dE/dt = (V−E)/R14, E étant CHIP_PU. Le code calcule les deux pôles et le pic E−V sans supposer la tension du condensateur de reset égale à V33. La comparaison de [180 points](sequence.py) avec LTspice sous PG ouvert donne 10,18 mV d’écart maximal si l’on remplace le retour plafonné par une source constante. En conservant la même loi par morceaux, cet écart descend à 0,323 mV.

À 88 µF, 10,6 µA et PG ouvert, la tension de CHIP_PU passe sous 0,30 V à 2,226 s en mode 3, 0,237 s en mode 4 et 1,636 s en mode 5. Les modes 0 à 2 convergent au-dessus du seuil dans cette hypothèse. Pour tenir 140 ms, il faudrait au plus 564 Ω équivalents, soit environ 5,85 mA en marche. Les 140 ms proviennent du délai minimal étudié en [H12](../12-verrou/README.md). Ce délai ne constitue pas un temps mort garanti après chaque arrêt.

La [fiche ESP32-S3](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf), table 2-13, impose 50 µs de stabilisation avant activation et 50 µs de reset bas. Pour une rampe linéaire jusqu’à 3,30 V, vérifier au minimum que CHIP_PU reste sous 0,825 V au cours des 50 µs suivant le plateau. [72 montées](resetH21.csv) à capacité effective minimale hypothétique de 50 %, R14 à 9,9 kΩ. Après repos à 0,30 V, le plus long front testé qui satisfait ce critère est de 1 ms à 1 µF, de 300 µs à 220 nF. Aucun ne passe à 100 nF. Avec 1,50 V résiduel, les trois valeurs échouent. Il faut encore contrôler la stabilité réelle, les paliers, la temporisation de désactivation et le comportement pendant le passage sous 3 V.

[18 descentes](descenteH21.csv) à 20 µF et C12 à 120 %, PG assimilé à un court-circuit derrière R11. Le pont réduit à son minimum de 6 543 Ω et R11 à 4 653 Ω donnent un pic E−V de 0,504 V à 1 µF et 0,149 V à 220 nF. Les autres résistances équivalentes de 975 et 2 686 Ω sont des sensibilités à un chemin supplémentaire. Elles ne représentent pas un transistor caractérisé. Les courants réels ESP, caméra et clamps peuvent changer entièrement la pente.

[Croisement des deux phases](sequence.csv) avec PG ouvert. Les délais de 106 et 246 ms représentent des essais de reprise rapide, le second incluant 140 ms supplémentaires. Pour le mode 5 à 220 nF, le premier délai testé passant les 18 coins est de 1,70 s pour une rampe de 100 ou 300 µs. Aucune durée jusqu’à 5 s ne suffit sur tous les coins à 500 µs ou 1 ms. Les résultats portent seulement sur la grille. Une interconnexion qui compterait sur un délai logiciel après un plantage serait insuffisante.

## Nomenclature et contrôles sur copies

Le [relevé JLCPCB](catalogue.csv) complète H19 avec C25908 et C852624. Résistances 0402. Pour l’option FB de précision avec C12 à 220 nF C326836, la variante Ac passe à 48 codes pour 116 pièces et B à 51 codes pour 116 pièces. La consommation nominale supplémentaire du pont vaut 1,485 mW. Sur deux heures, environ 0,89 mAh ramené au pack à 3,7 V et 90 % de rendement hypothétique. Ce calcul n’est pas une preuve d’autonomie. La variante économique FB1 réutilise C11702 au prix d’une plage de tension plus large. Les prix de [cout.csv](cout.csv) couvrent uniquement les composants répertoriés au périmètre H19.

[Six contrôles KiCad](kicad.py) sur copies éphémères de P1E, sans déplacement de piste. Le script change les valeurs dans le symbole, la feuille et le PCB, réexporte et relit les réseaux. Les valeurs d’achat restent séparées. À chaque fois, DRC et parité à zéro, aucun non-connecté PCB, mêmes dix erreurs ERC U1 préexistantes. Ce contrôle concerne uniquement les substitutions des quatre passifs. Les modes 2 à 4 restent des contre-essais électriques sans implantation. Le contour du témoin reste en conflit avec le boîtier [H20](../20-module/README.md).
