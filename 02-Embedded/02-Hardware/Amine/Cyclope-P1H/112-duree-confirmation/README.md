# H112 · Filtrage de la confirmation de démarrage caméra

**Décision avant routage.** Pour la maquette, reprendre les deux portes de [H111](../111-double-condition/README.md), déplacer le filtre sur GPIO38 et essayer R112 de 47 kΩ, C112 de 4,7 nF et R113 de 4,7 kΩ. Ce réseau rejette l’impulsion isolée de 500 ns et la salve courte étudiée. Une salve plus longue peut encore libérer RESETB. **La durée continue du niveau haut n’est pas garantie.** La variante reste hors du produit.

[Exigences](exigences.md) · [Schéma du banc](DVP.pdf) · [AMDEC](AMDEC.csv) · [Contrôles](verification.txt) · [Essais logiciels](essais.txt)

## 1. Affectation au matériel

Dans CYCLOPE_GEN3_HW, GPIO38 commande toujours CLK1 et D2 de U601. Il charge maintenant C112 à travers R112. R113 relie ce point à CLK2 et limite le courant du condensateur si V33 tombe. U110 pilote uniquement CLR2_N. U111 conserve la condition sur la préparation. Garder la résistance de rappel bas R163 de H60 hors de la feuille, GPIO12 en drain ouvert sous DOVDD et le maintien de RESETB de H109. Ne connecter aucun rappel au 3,3 V sur GPIO12.

Les hypothèses de seuil s’appuient sur les fiches du [SN74HCS74](https://www.ti.com/lit/ds/symlink/sn74hcs74.pdf) et du [SN74LVC1G97](https://www.ti.com/lit/ds/symlink/sn74lvc1g97.pdf). Les seuils de la bascule à la tension exacte de la carte restent à qualifier. Les six bancs LTspice 26.2.1 sont comportementaux à 27 °C. Leurs 198 lignes de résultats correspondent à des scénarios de sensibilité, avec plusieurs chemins sur une partie des bancs. Aucun modèle fabricant complet ni essai sur module.

## 2. Quel signal temporiser ?

[28 scénarios, trois chemins par scénario](duree.csv). H111 temporise la fin de l’effacement. La variante « plus » ajoute 1 kΩ et 4,7 nF sur D2. La variante « depl » déplace le réseau initial de 4,7 kΩ et 4,7 nF vers GPIO38 en laissant D2 direct. Les valeurs 1 indiquent que Q2 est monté. Les seuils hauts valent 1,6 et 2,32 V. Les temps sont comptés depuis le début de la confirmation.

|Essai|H111|Filtre D2 supplémentaire|Filtre déplacé|
|---|---:|---:|---:|
|Confirmation normale, délai de Q2|10,91 à 30,50 µs|10,91 à 30,50 µs|12,78 à 32,33 µs|
|Perte de GPIO12 et parasite de 500 ns, cas rapide|1|0|0|
|GPIO38 haut dès la préparation, deux coins|2/2|2/2|0/2|
|45 impulsions de 500 ns espacées de 500 ns|1/2|1/2|0/2|
|45 impulsions de 900 ns espacées de 100 ns|2/2|2/2|2/2|

Un RC additionne les contributions de plusieurs impulsions. Les deux filtres courts ne suffisent donc pas à établir une durée minimale ininterrompue.

## 3. Décharge rapide et retours

[48 cas](decharge.csv) avec R112 à 4,7 kΩ. Le trajet optionnel de décharge va du condensateur vers GPIO38 via une résistance et une [BAT54H](https://assets.nexperia.com/documents/data-sheet/BAT54H.pdf). La diode est modélisée par 0,15 ou 0,35 V et 5 Ω. Les deux coins associent le pilote de 20 ou 65 Ω, les tolérances des composants et les niveaux des rails. Le signal est à 1 MHz pendant 44 périodes.

|Résistance de décharge|Pic de CLK2 à 90 %|Pic à 99 %|Courant diode maximal en arrêt commandé|
|---|---:|---:|---:|
|Branche absente|2,735 V|3,002 V|0|
|100 Ω|1,063 V|2,452 V|25,84 mA|
|220 Ω|1,328 V|2,694 V|13,20 mA|
|330 Ω|1,493 V|2,783 V|9,11 mA|

Écarter cette branche. Elle coûte deux placements, ne rejette pas les salves à 99 % et maintient GPIO38 jusqu’à 3,17 V après passage en haute impédance dans le modèle à 100 Ω. Le code C426769 est en SOD-123F. Aucun courant de décharge admissible de la carte ne se déduit de ces simulations.

[40 chutes avec R112 à 4,7 kΩ](chute.csv) et [20 avec R112 à 47 kΩ](rail.csv). Le modèle impose V33 décroissant exponentiellement et deux écrêteurs hypothétiques vers V33. Comparaison des maxima au niveau de CLK2 pour la variante 47 kΩ.

|Constante de chute de V33|Sans R113|Avec R113 à 4,7 kΩ|
|---|---:|---:|
|2 ns, sensibilité extrême|196,90 mA|12,79 mA|
|1,6 µs|7,97 mA|0,56 mA|
|16 µs|0,832 mA|0,261 mA|
|264 et 1 452 µs|0|0|

À 16 µs, la charge de retour reste proche de 12,17 nC avec R113. Le cas extrême de 2 ns demande encore environ 38,54 mA à l’écrêteur du côté GPIO38, qui reste directement connecté aux entrées D2 et CLK1. La limite absolue de 20 mA d’une entrée HCS n’est ni une limite d’exploitation ni une autorisation pour le WROOM. Le partage entre les broches, les parasites de piste et les réponses thermiques sont inconnus. La rampe de 2 ns est un test de sensibilité sans justification comme défaut réel. Établir la rampe mesurée avant de conclure.

## 4. Choix de la constante de temps

[42 cas](long.csv). Le seuil haut de CLK2 varie ici de 1,2 à 2,32 V. Le cas lent impose 80 % de 3,094 V en sortie haute et une fuite de 1 µA. Le cas rapide impose 3,465 V, un niveau bas de 0,1 V et une fuite opposée. C112 vaut 4,7 nF ±5 %, les résistances sont à 1 %. La durée de confirmation est 1,6 ms.

|R112|Délai normal Q2|Salve 45 × 900 ns à 1 MHz|Salve 100 × 9 µs à 100 kHz|
|---|---:|---:|---:|
|4,7 kΩ|8,2 à 66,7 µs|1/2 libération|1/2 libération|
|47 kΩ|77,1 à 746,6 µs|0/2|1/2 libération|
|100 kΩ|154,6 µs au coin rapide, aucun front au lent|0/2|1/2 libération|

La mesure t35 de longH112.log est explicitement en échec. La trace atteint 2,269 V au maximum contre un seuil de 2,32 V. Le contrôle vérifie l’absence de front et conserve cet échec. La marge correspondante à 47 kΩ est seulement de 100 mV avant bruit. Le générateur de fuite constant peut produire −52 mV au repos dans le modèle. Cette excursion est une limite du modèle. La décharge de 150 µs retenue en H111 est trop courte pour la nouvelle variante.

## 5. Séquence et logiciel

[20 scénarios](cycle.csv) des deux bascules. La première impulsion de 1 µs intervient à 5,05 ms. Le banc suppose les rails stables et XCLK valide à 5,1 ms. GPIO12 est libéré à 7,2 ms, GPIO38 monte à 7,202 ms pendant 1,6 ms. RESETB atteint 2,3 V après 77,87 à 747,68 µs. Les deux coins rejettent l’absence de préparation, le parasite isolé après perte et la salve courte. Le blocage haut dès la préparation est rejeté avec cette attente de plus de 2 ms. L’essai comprimé à 100 µs du banc précédent accepte ce blocage au coin lent à 47 kΩ. La phase d’apparition du défaut compte.

Deux contre-exemples subsistent. Sans préparation, si GPIO12 est libéré 1 µs après GPIO38, les deux coins activent la caméra. Une salve de 1 ms à 90 % de rapport cyclique l’active au coin rapide. Ces scénarios imposent GPIO12 déjà interprété par les portes logiques. La capture vidéo, XCLK physique et la durée de 20 ms après reset sont hors de ce banc qui écourte la phase active.

Pour CYCLOPE_GEN3_ESP32CAMSW, le [prototype](depart.hpp) impose 2 ms de décharge, une préparation de 0,5 à 1,5 µs, puis une confirmation de 1,5 à 1,8 ms commencée 1,5 à 3 µs après libération de GPIO12. Garder les conditions de H111 et les 20 ms après RESETB haut. Les 7 936 cas logiques supposent une opération atomique. Les 375 tests aux limites donnent 54 admissions et 321 refus. L’adaptateur Xtensa de 438 octets reste sans implémentation physique. La vérification logicielle a posteriori ne protège pas contre une activation prématurée.

## 6. Intégration et rejeu

[Projection KiCad](kicad.txt) sur quatre couches. Dix placements dont sept passifs 0402 ou 0603, six codes [JLCPCB](catalogue.csv), 0,2566 à 0,4457 USD hors pose. Une pose de plus que H111. Le rectangle de 110,44 mm² est identique sur ce banc sans pistes. ERC, géométrie à 0,15 et 0,20 mm et parité passent. Les 47 broches sont vérifiées et 27 connexions restent à router. J0 représente les interfaces du reste du produit.

Exécuter banc.py, decharge.py, chute.py, long.py, cycle.py et rail.py avec Python 3, puis les six .cir avec LTspice en mode batch. Comparer `python3 -B controle.py` à verification.txt, exécuter `bash test.sh` avec g++ et les outils Xtensa ESP32-S3 dans PATH et rejouer kicad.py avec KiCad 9 dans une copie. Conserver H111 et H112 comme témoins. Le point de décision suivant est la possibilité de distinguer matériellement un niveau continu d’une succession de fronts sans augmenter encore la nomenclature.
