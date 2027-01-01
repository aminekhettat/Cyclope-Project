# H94 · Capture vidéo et fin de pointe radio

**Décision.** Conserver la consigne à 3,3 V et le WROOM. Décaler l’envoi de l’image mérite un essai d’autonomie. Cette action seule ne garantit pas les onze niveaux vidéo. La variante de pont à 0,1 % reste un témoin. Aucune modification du schéma ni du routage.

[Exigences](exigences.md) · [Protocole matériel et logiciel](banc.md) · [AMDEC](AMDEC.csv) · [Contrôles](verification.txt)

## 1. Quel instant observer ?

L’étude reprend les trois traces de commutation du [TPS63802 en H07](../07-conversion/formes.csv) à 858 mA. La chute de courant peut simultanément faire remonter le seuil haut du WROOM et laisser DOVDD en récupération. Dans les 24 configurations étudiées, la marge haute minimale apparaît entre la fin du palier et la fin de la trace. Mesurer aussi la descente du courant.

[72 simulations ngspice](ng.csv) · [24 enveloppes](nappe.csv). Exemples sous une chute supposée de 300 mV dans la régulation caméra et 40 mΩ par conducteur de nappe.

|Source H07|Alimentation des ALDO|DOVDD min|AVDD min|Marge haute pendant la pointe|Marge haute à la retombée|
|---|---|---:|---:|---:|---:|
|0, pack faible|SYS|2,484 V|2,402 V|−47,1 mV|−193,2 mV|
|0, pack faible|3,3 V|2,706 V|2,698 V|+132,0 mV|−12,4 mV|
|2, source haute|3,3 V|2,706 V|2,698 V|+66,3 mV|+1,9 mV|

La marge de +1,9 mV est inférieure à l’effet maximal observé en décalant la phase des appels caméra de 10 µs, soit 5,69 mV sur l’ensemble des cas. Avec 147,106 mΩ par conducteur et ALDOIN régulé, DOVDD tombe à 2,695 V. Le seuil de 2,700 V est celui du projet avec la porte d’horloge, distinct de la tension minimale du capteur seul. Les limites des trois rails sont respectées dans 2/12 configurations sur SYS et 6/12 sur V33. Vérifier les restrictions de polarisation de l’AXP et le profil usine avant tout changement d’ALDOIN.

### Construction du modèle

- Extraire par µs les minima de SYS et V33 et le maximum de V33 entre 550 et 760 µs. Les extrema peuvent être décalés dans un intervalle. Conserver les trois sources H07, deux alimentations des ALDO, deux résistances de conducteur et deux chutes de régulation de 150 ou 300 mV.
- Rejouer chaque cas à pas maximal de 10 puis 5 ns avec les appels à 1 µs, puis 10 ns avec les appels à 11 µs. Écart maximal de 0,438 mV sur les extrema contrôlés entre les deux pas. Le script reprend le réseau H64 à masses séparées, 5 nH et 1 µF par rail, appels de 12,8, 35 et 80 mA. Le cœur hybride est imposé à 1,47276 V avant nappe.
- Pour chaque ALDO, la cible est le minimum de 2,716 V et de la tension disponible moins la chute. La source débite entre 0 et 300 mA avec 0,25 Ω dynamique et 1 µF en sortie, selon l’hypothèse H07. La résistance de chemin de 175 mΩ de H64 reste en série. Vérifier ces deux contributions séparément sur carte. La charge ne rétroagit pas sur les formes H07.
- Calculer la marge haute par 0,95 × DOVDD local + potentiel de DGND − 0,75 × V33. Le rapport 0,95 est hypothétique. La colonne fraction_50 donne le rapport minimal pour garder 50 mV à chaque instant. Une valeur supérieure à 1 rend cet objectif inaccessible dans le modèle. Ce calcul d’enveloppe commun aux onze lignes complète les fronts individuels de [H85](../85-ov3660/README.md). Il exclut bruit, diaphonie et temps d’établissement.

## 2. Baisser la pointe suffit-il ?

Le modèle de réponse du premier ordre compare 400 et 858 mA agrégés. Ces deux sollicitations sont des scénarios de charge. Aucune économie radio mesurée ne peut en être déduite. Pour chaque sollicitation, 12 combinaisons croisent 12, 24 ou 36 µF effectifs et 1, 3, 6 ou 10 µs de réponse. Les deux extrêmes de pont servent à encadrer chaque combinaison. Les 65 cas de nappe de H87 qui respectent les rails fixent la marge. La colonne MH_96_mV conserve les autres cas.

|Pont haut / bas|Pointe|3,0 à 3,6 V|Haut positif|Rails WROOM et réserve ≥ 50 mV|
|---|---:|---:|---:|---:|
|56 kΩ 1 % / 10 kΩ 0,1 %|400 mA|12/12|9/12|0/12|
|Idem|858 mA|9/12|4/12|0/12|
|Deux résistances à 0,1 %, dérives opposées|400 mA|12/12|10/12|3/12|
|Idem|858 mA|9/12|6/12|1/12|

[Modèle de référence](sensibilite.csv) · [Variante de précision](precision.csv). Un seul cas à 858 mA après dérive atteint 52,18 mV, avec 36 µF effectifs et 1 µs de réponse. Sur les 96 cas de nappe, il reste 39,61 mV. La réserve de 50 mV est une hypothèse exploratoire. La capacité effective sous tension, les temps de réponse et le niveau haut de l’OV3660 restent à confirmer.

Le modèle analytique superpose les quatre changements de pente de courant. Le premier filtre représente la réponse du convertisseur. Le second utilise R = 30 µs / C, avec 15 mΩ d’ESR et 80 mΩ de distribution. Le remplacement de la résistance haute translate la consigne dans ce modèle linéaire. Les deux résistances de précision dérivent en sens opposé de 25 ppm/°C sur 45 °C, soit 1 125 ppm chacune. La référence varie de ±1 % et le courant de broche de ±100 nA. Ce scénario ne garantit pas la précision en économie d’énergie du [TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf).

### Impact sur la nomenclature

Le [relevé JLCPCB](catalogue.csv) indique les quatre références en stock à la consultation. Pour le pont proposé en H07, remplacer C25796 par [C852845](https://jlcpcb.com/partdetail/C852845), Yageo RT0402BRD0756KL, conserve 56 kΩ, le format 0402 et le courant nominal de 50 µA. Surcoût indicatif de 0,0145 à 0,0238 USD par carte aux bornes de prix correspondantes. Le gain de marge calculé sans dérive est de 19,15 mV. Le bas reste [RT0402BRD0710KL](https://www.yageogroup.com/component-documentation/download/specsheet/RT0402BRD0710KL). L’alternative [C853330](https://jlcpcb.com/partdetail/C853330) moins chère doit être comparée en coefficient thermique. Aucun achat.

## 3. Force des preuves

1. [LTspice à 400 mA](frontH94.cir) fournit les [24 premières traces complètes](front400.csv). La suite à 858 mA a cessé de fournir de nouveaux cas après 27 traces à la rédaction. Comparer les 24 cas à 858 mA aux [mesures H07](../07-conversion/frontH07.csv) déjà terminées. Écarts maximaux au calcul à pas de 20 ns inférieurs à 0,001 mV à 400 mA et 0,551 mV à 858 mA.
2. [Rejeu ngspice du pont](pont.py) sur les 48 variantes de précision, 96 extrema à moins de 0,002 mV du calcul. Les deux méthodes partagent les mêmes hypothèses physiques.
3. [Modèle TI adapté](../../Cyclope-P1F/Complement/TPS63802_TRANS.LIB), [trapèzes](captureH94.cir) et [Gear](gearH94.cir). Le premier calcul à 400 mA progresse à pas infimes près de 325,533 µs, le deuxième reste en cours. Aucun résultat de ces deux calculs n’est utilisé. La charge démarre à 570 µs. Le modèle signale un coefficient d’émission de diode faible. Ne pas attribuer les résultats de la réponse du premier ordre au modèle constructeur.
4. Pour reproduire les tableaux avec Python 3 et ngspice 45.2, lancer python3 -B recouper.py puis bash verification.sh. Pour régénérer les mesures LTspice à 400 mA, utiliser python3 -B extraire_front.py suivi du chemin de frontH94.raw avec son journal adjacent. Les deux circuits à commutation nécessitent le fichier LIB dans leur répertoire de calcul.

L’AMDEC reste ouverte. Privilégier la mesure conjointe de V33 et du niveau vidéo à la retombée avant de choisir entre la liaison directe et l’adaptation H86.
