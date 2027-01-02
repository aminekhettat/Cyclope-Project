# H257 · Qui libère la caméra après la rampe ?

Le [contrôle à 799 µs](Montee.csv) confirme que la tension WROOM reste supérieure à 3,15 V après son premier franchissement à 402,240 µs. La charge cumulée atteint 475 mA entre 600,1 et 700 µs. Le [bilan statique H269](../269-supervision/README.md) complète le contrôle de U81. Les transitoires locaux restent à mesurer.

**Ne pas autoriser la caméra à partir du seul PG simulé dans Direct.** Sur H227 le superviseur U81 surveille V33. La chute estimée à 3,183 V de SYS dans [H255](../255-source/README.md) ne permet donc pas de déduire le comportement de son reset. Tant que ESP_EN est bas et que la logique est alimentée dans son domaine valide, U301 inhibe les trois demandes caméra. Après libération du WROOM, maintenir ces demandes basses jusqu’au contrôle logiciel de la source, des ALDO et de l’absence de tension résiduelle en aval. Garder les contrôles entre rails de [H168](../168-rearmement/rails.hpp).

## Chaîne matérielle observée

L’[extraction KiCad](extraire.py) sur copie de H227 recoupe avec H154 les [contacts](Broches.csv) de huit réseaux, dont PG_MR et les trois validations de U301. Les valeurs sont celles de H227. Aucune modification du schéma ni du routage.

1. U3.5 et U56.6 peuvent chacun tirer PG_MR à zéro. Le [TPS63802, pages 6 et 13](https://www.ti.com/lit/ds/symlink/tps63802.pdf#page=6) libère PG sous conditions de VIN, EN et protections, avec 95 % typiques à la montée. Le franchissement de 2 V dans Direct ne simule ni U56 ni l’entrée de U81.
2. U56 surveille V33_EN par R85 et R56. Son alimentation et MR sont sur V33. CT est ouvert. Le [TPS3808G01, pages 6 et 7](https://www.ti.com/lit/ds/symlink/tps3808.pdf#page=7) spécifie 12 à 28 ms après qualification. Le début de ce délai dépend de VDD, MR et SENSE. Le modèle Direct force EN indépendamment du pont et de son pilote.
3. Le [MAX811T, pages 2 et 3](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX811-MAX812.pdf#page=2) reçoit PG_MR et surveille sa propre alimentation avec un seuil entre 3,00 et 3,15 V. Lorsque toutes les conditions sont revenues, le maintien de reset est de 140 à 560 ms. Si U56 est le dernier à se libérer et V33 déjà qualifié, l’intervalle cumulé est de 152 à 588 ms depuis la qualification de U56, hors propagation et montée de MR. Si U3 est le dernier, compter le délai de U81 depuis la dernière condition satisfaite. Même les 800 µs prévus par Direct ne couvrent pas cette séquence.
4. U81.2 pilote U4.3 et les entrées 2, 5 et 10 de U301. Le [WROOM, pages 16 et 28](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf#page=16) demande 50 µs de stabilisation avant EN et 50 µs sous le niveau de reset pour le réinitialiser. Les seuils de la [porte SN74HCS08, page 5](https://www.ti.com/lit/ds/symlink/sn74hcs08.pdf#page=5) sont tabulés à 2, 4,5 et 6 V. Une interpolation à 3,3 V ne serait pas une garantie. Vérifier la montée réelle aux quatre récepteurs, y compris si un rail chute alors que les autres restent actifs.

## Sensibilité CEM de PG_MR

Les [pistes sur une même couche](Voisins.csv) à moins de 0,30 mm de PG_MR comprennent sur B.Cu CLR2_N sur 2,764 mm, RUN sur 1,865 mm et PWDN sur 1,342 mm. Les jeux minimaux respectifs sont de 259, 170 et 294 µm. Sur In2, ESP_EN longe RUN sur 12,074 mm et GPIO12 sur 8,216 mm, avec 153 et 110 µm de jeu minimal. Les longueurs mesurent la partie de la piste victime dans le voisinage, croisements compris. Elles ne donnent pas la capacité. Les pastilles, vias, autres couches et effets de plan demandent une extraction distincte. Ne pas appliquer le modèle de MR à ESP_EN, qui possède une sortie active.

Le [banc LTspice](Reset.cir) complète [H150](../150-v33/clrH142.cir) avec le rappel interne de MR à 10 ou 30 kΩ en parallèle avec R11 à 101 kΩ, hypothèse +1 %. Le point bas de fonctionnement choisi vaut 3,16 V sur U81. Une fuite totale de 0,5 µA et un front descendant cumulé de 3,6 V en 0,5 ou 5 ns sont des hypothèses de contrainte. Les agresseurs sont représentés par une capacité équivalente, le signal est initialement relâché. Un tel écart de tensions entre domaines n’est pas établi sur la carte. Le seuil haut est 2,212 V, le seuil bas 0,790 V. À 3,6 V commun, un rappel interne de 10 kΩ et R11 à 99 kΩ appellent au plus 397 µA au niveau zéro. Chaque drain seul est spécifié à 0,4 V maximum au point de 1 mA sous ses conditions de validité.

| Charge / couplage, pF | Minimum LTspice | Garde haute | Durée calculée sous VIH |
|---|---:|---:|---:|
| 5 / 1 | 2,550 V | +338 mV | 0 ns |
| 5 / 2 | 2,121 V | −91 mV | 15,0 ns |
| 5 / 3 | 1,800 V | −412 mV | 67,6 ns |
| 10 / 3 | 2,318 V | +106 mV | 0 ns |

Tableau à 30 kΩ et 0,5 ns. Sur [48 cas](Couplage.csv), huit sortent du niveau haut garanti, aucun ne descend au niveau bas garanti. La note 3 du MAX811 indique une immunité **typique** à 100 ns. Aucune garantie de reset ou d’immunité dans la zone intermédiaire. Ne pas ajouter de condensateur sans vérifier le retard de libération, les fronts de coupure et la capacité effective. Pour une charge de 5 pF, le partage de charge instantané donne une limite de 1,758 pF au coin faible. Mesurer simultanément TP24, TP4, V33 près de U81 et les agresseurs avec des sondes à faible capacité caractérisée. Une sonde de 5 pF pourrait à elle seule modifier la conclusion du cas 5 / 3.

Le [journal](Reset.txt) contient 96 mesures. Écart maximal de 0,118 µV par rapport au [calcul RC](couplage.py) sur le minimum et la valeur à 12 ns. La durée sous VIH inclut le retour exponentiel calculé au-delà de la simulation de 13 ns. Les modèles sont passifs et linéaires. Il reste à qualifier les rebonds de masse et la réponse réelle des circuits, le maintien des demandes basses pendant le reset et la décharge effective. Aucune mise sous tension réalisée.

Sous jetable.py à priorité basse, utiliser dans ce dossier `python3 cpu.py kicad /usr/bin/python3 extraire.py`, puis `python3 cpu.py calcul python3 couplage.py`. Sur banc vierge exécuter `python3 lancer.py`, puis `python3 cpu.py recoupe python3 couplage.py`. Le lanceur protège le journal déjà archivé.

## Observation du témoin à 410 µs et prolongement à 550 µs

Les [franchissements interpolés](Montee.csv) montrent 3,15 V à 401,332 µs en sortie de U3 puis à 402,240 µs au port WROOM, soit 0,908 µs d’écart. La tension de U81 n’est pas observée à son propre port. À 410 µs, les deux tensions atteignent 3,373 et 3,353 V, avec PG encore sous 0,78 mV. U3 franchit déjà trois fois 3,3 V à la montée et deux fois à la descente. Le premier franchissement ne prouve donc pas la stabilisation. La prolongation à 550 µs montre ensuite une crête WROOM de 3,437 V et PG à 2 V vers 440,835 µs. Voir le [premier palier](../250-temoin-u3/README.md). Reproduire avec `python3 cpu.py seuils python3 montee.py` sur les traces H254.
