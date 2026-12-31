# F2, F3, F5 et F7 · Résister aux fuites sur les commandes caméra

**Construire la comparaison sur charges fictives avant de choisir la version.** La variante Filtre rend les commandes plus robustes à une fuite de 10 kΩ dans le modèle, avec une pénalité de 28 mW en marche. La conserver pour le banc IN29. Garder la 64 comme témoin énergétique. Aucune des variantes ne couvre une fuite de 1 kΩ. Ne pas commander les cartes ni brancher la caméra.

[Schéma Filtre](Principal.pdf) · [Carte Filtre](KiCad/Filtre/Principal.kicad_pro) · [Intermédiaire](KiCad/Inter/Principal.kicad_pro) · [Témoin](../64-reprise/KiCad/Reserve/Principal.kicad_pro) · [Nomenclature groupée Filtre](ensemble.csv)

## 1. Choisir les rappels

Au [lot 70](../70-sequence/README.md), GPIO39 réinitialise U401 sur perte de communication. Ses commandes deviennent alors des entrées. L’eau ou des résidus peuvent polariser les circuits en aval. Pour une fuite de 10 kΩ directement sur EIO vers 3,6 V, le pont donne 3,6 × R205 / (10 000 + R205). Le résultat passe de 1,15 V à 0,229 V avec 680 Ω. Une résistance série trop élevée réduirait aussi la tension disponible pendant la marche.

|Repères|Témoin 64|Inter|Filtre|Fonction|
|---|---:|---:|---:|---|
|R201|4,7 kΩ|1,5 kΩ|1,33 kΩ|Inhiber PRE|
|R205 et R206|4,7 kΩ|1 kΩ|680 Ω|Inhiber VIO et AVDD|
|R208 à R210|1 kΩ|680 Ω|680 Ω|Limiter le courant vers les trois condensateurs de 10 nF|
|R301|10 kΩ|1,5 kΩ|1,5 kΩ|Maintenir OE_N haut|
|R302|10 kΩ|1,5 kΩ|1,5 kΩ|Maintenir SCCB_EN bas|

Le [TPS2553-1](https://www.ti.com/lit/ds/symlink/tps2553-1.pdf) spécifie 0,66 et 1,1 V pour les niveaux bas et haut. Les [TLV755P](https://www.ti.com/lit/ds/symlink/tlv755p.pdf) demandent 0,3 et 1 V. Pour [U303](https://www.ti.com/lit/ds/symlink/tca9406.pdf), le calcul prend 0,35 × 1,65 et 0,65 × 1,95 V avec VIO établie. Les [adaptateurs parallèles](https://www.ti.com/lit/ds/symlink/sn74axc8t245.pdf) imposent 0,8 et 2 V sur OE_N. La relecture du [TCA9538](https://www.ti.com/lit/ds/symlink/tca9538.pdf) impose 0,2 et 0,8 fois V33 entre 3 et 3,6 V.

## 2. Interpréter le banc LTspice

[Circuit](rappels71.cir) · [Journal](rappels71.log) · [Mesures](mesures.csv) · [Marges en mV](bilan.txt)

Chaque case compte les combinaisons qui satisfont simultanément le repos à 195 µs, la commande et sa relecture 60 µs après activation, puis le repos et sa relecture 300 µs après ouverture. Les douze cas combinent trois tensions, deux jeux de tolérances et deux emplacements de fuite, avant ou après la résistance série. La branche EIO représente aussi EANA, de mêmes valeurs nominales.

|Variante|1 MΩ|47 kΩ|10 kΩ|1 kΩ|
|---|---:|---:|---:|---:|
|Témoin|12/12|0/12|0/12|0/12|
|Inter|12/12|12/12|6/12|0/12|
|Filtre|12/12|12/12|12/12|0/12|

À 10 kΩ, Filtre donne au minimum 64,8 mV de marge au repos, 87,1 mV en relecture au repos, 383,2 mV en commande et 479,5 mV en relecture active. Les deux jeux associent résistances à ±1 % et capacités de 6 ou 11 nF. Les fuites changent de sens pour contrarier chaque état. Les courants perturbateurs de 1 à 10 µA et les sorties de 50 Ω sont des hypothèses. Les valeurs sont des points de grille, sans garantie statistique ni immunité IEC.

À 3 V, U401 garantit au moins 2,6 V pour 8 mA en source. Une série de 680 Ω à −1 % limite à 5,35 mA la charge d’un condensateur initialement vide à 3,6 V. En régime établi avec 2,6 V disponibles, 686,8 Ω en série et 673,2 Ω en parallèle avec une fuite de 10 kΩ à la masse, le calcul donne environ 1,24 V sur EIO. Vérifier également les fronts sur OE_N et SCCB_EN, qui ne disposent pas de ces résistances série. Les pics capacitifs directs et l’état avec VIO absente ne sont pas qualifiés.

## 3. Prix énergétique et réalisation

En régime actif sans fuite, les trois commandes de rail, OE_N bas et SCCB_EN haut consomment ensemble 2,397 mA pour le témoin, 9,842 mA pour Inter et 10,895 mA pour Filtre sous 3,3 V, sorties idéales. L’écart Filtre vaut 8,498 mA soit 28,0 mW ou 56 mWh sur deux heures de fonctionnement continu. Il s’ajoute au [budget thermique](../69-cadrage/README.md) si celui-ci ne comprend pas déjà ces rappels. Mesurer le courant réel avant toute extrapolation au pack.

[Contrôle des achats](achats.py) et [relevé JLCPCB](catalogue.csv) du 31 décembre 2026. Les trois références [C25130](https://jlcpcb.com/partdetail/C25130), [C25867](https://jlcpcb.com/partdetail/C25867) et [C276261](https://jlcpcb.com/partdetail/C276261) étaient indiquées en stock. Huit valeurs modifiées, aucun nouveau code. La nomenclature groupée recense 194 positions d’achat et 60 codes, hors pastilles et articles externes. Le stock global reste à reconfirmer.

Les deux projets passent ERC, DRC et parité, sans liaison ouverte. Le fichier carte est identique au témoin après neutralisation des huit valeurs. Les empreintes et l’encombrement de [l’assemblage](../66-fils/Cyclope-Fils.blend) sont conservés.

## 4. Reproduire et instruire IN29

Exécuter python3 variante.py puis python3 controle.py et python3 achats.py dans ce dossier. Après simulation batch, lancer python3 bilan.py. Le script catalogue.py lit les pages JLCPCB enregistrées sous leur code dans le répertoire fourni en argument.

Tester les deux côtés de chaque résistance avec une boîte à décades, pendant l’allumage, pendant la marche et après défaut du bus. Relever les cinq commandes, PRE, VIO, AVDD et le courant V33. Vérifier les délais et la relecture aux variations de température. Refaire après vibration et exposition à l’humidité selon un protocole approuvé. Les fuites simultanées entre pistes, le défaut de masse et le gel du processeur restent à couvrir. IN6 et IN29 restent ouverts.
