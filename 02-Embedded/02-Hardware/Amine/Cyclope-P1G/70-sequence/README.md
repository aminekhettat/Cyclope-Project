# F1, F3 et F7 · Commander les alimentations de la caméra

**Décision de banc.** Remplacer l’initialisation globale 0x80 du [lot 26](../26-commande/README.md) par l’activation progressive ci-dessous pour les essais caméra. Garder USB500 et STOP en entrée avec les rappels de 680 Ω. Le mode USB500 et l’arrêt demandé par le logiciel ne sont donc pas disponibles dans cet essai. La coupure matérielle du produit reste à vérifier indépendamment.

[Banc Arduino](BancSequence/BancSequence.ino) · [Séquence commune aux tests](BancSequence/sequence.h) · [Résultats](tests.txt) · [LTspice](reset70.cir) · [81 simulations](mesures.csv)

## Pourquoi séparer les registres

Une remise à zéro du [TCA9538, §8.3.3 et §8.6](https://www.ti.com/lit/ds/symlink/tca9538.pdf) rétablit les directions en entrée et les données de sortie à un. Si elle survient entre la vérification des données et l’écriture des directions, chaque sortie activée peut passer à un. Le registre 1 relit la mémoire de sortie. Le registre 0 renseigne les niveaux logiques vus sur les broches. Le pilote compare les deux et vérifie aussi la polarité et les directions. CHG_N peut changer et reste exclu de la comparaison des niveaux.

|Étape sur charges fictives|Données hex. registre 1|Directions hex. registre 3|Effet demandé|
|---|---|---|---|
|Précharge|08|FF|Tout en entrée|
|Repos|08|F7|OE_N haut, sorties parallèles isolées|
|1|09|F6|PRE seul|
|2|0B|F4|Ajouter VIO|
|3|0F|F0|Ajouter AVDD|
|4|1F|E0|Autoriser SCCB|
|5|17|E0|Abaisser OE_N|
|6 à 10|1F, 0F, 0B, 09, 08|E0|Isoler puis retirer AVDD, VIO et PRE|

Lors de la montée, écrire et vérifier les données **avant** de modifier la direction. Les nouvelles sorties demeurent en entrée tant que la vérification n’a pas abouti. En descente, conserver les directions et modifier uniquement les données. Au premier défaut détecté, commander GPIO39 bas sans écriture I²C supplémentaire. Une remise à zéro peut tout de même interrompre puis rétablir les rails précédents. Aucun retour analogique ne garantit la stabilité de VIO et AVDD.

## Vérification de la conception

- **KiCad.** Le [contrôle](bilan.py) relit les seize broches de U401, les deux lignes I²C, RESET et FAULT_N côté U4 et les cinq résistances du modèle. La [carte 64](../64-reprise/KiCad/Reserve/Principal.kicad_pro) passe les [ERC](Reserve-erc.rpt) et [DRC](Reserve-drc.rpt), sans défaut de parité ou liaison ouverte. [Correspondances caméra](interfaces.csv).
- **Logiciel.** [Tests C++](test.cpp) avec ASan et UBSan. Sur un cycle nominal, 148 lectures et 16 écritures. Les 164 échecs de transaction, 148 inversions du bit 0 à la lecture, 16 pertes d’acquittement après écriture et 74 défauts échantillonnés provoquent tous une demande de reset. Les lignes 3 et 4 des résultats balaient les 164 positions, seules les lectures ou écritures respectives injectent un défaut. Parmi 164 remises à zéro autonomes, 157 sont détectées et sept sont transparentes aux positions 1 à 5 et 163 à 164, au repos. Le modèle vérifie les niveaux autorisés à chaque écriture. Une panne qui fige le processeur ou bloque définitivement la fonction I²C échappe à cette stratégie.
- **LTspice.** [Journal](reset70.log). Réinitialisation juste avant la première écriture de direction, sortie haute modélisée par 100 Ω, alimentation 3 à 3,6 V, repli après 0,5, 10 ou 100 ms. Les quatre chemins étudiés sont indépendants. Les crêtes suivantes en volts sont les maxima de neuf essais par ligne.

|Direction initiale|Fuite vers V33|USB500|STOP|CAM_REQ|SCCB_EN|
|---|---:|---:|---:|---:|---:|
|80|1 MΩ|3,139|3,139|2,917|3,565|
|E0|1 MΩ|0,003|0,003|2,917|3,565|
|F7|1 MΩ|0,003|0,003|0,017|0,036|
|F7|10 kΩ|0,229|0,229|1,078|1,800|
|F7|1 kΩ|1,457|1,457|2,525|3,273|

**IN29 reste ouvert.** En haute impédance, à 3,6 V et 10 kΩ de fuite, CAM_REQ vaut 3,6 × 4,7 / (10 + 1 + 4,7) = 1,078 V. Le reset seul ne supprime pas cette tension. Le modèle ne démontre ni l’état interne du TPS2553-1 ni la durée d’activation réelle. Comparer les rappels, l’immunité aux fuites et la marge haute avant modification du cuivre.

## Reproduire et mesurer

1. Rejouer reset70.cir en batch dans LTspice. Lancer bash verifier.sh puis bash compiler.sh avec Arduino CLI et esp32:esp32 4.0.0. [Compilation](compilation.txt) pour ESP32-S3 N16R8 sans téléversement.
2. Préparer un banc isolé, sans pack, sans capteur et sans port humain. Simuler les charges et relever V33, GPIO39, FAULT_N, PRE, VIO, AVDD, OE_N, SCCB_EN, STOP et USB500. Ne pas exécuter en parallèle avec les bancs de jauge et de capture.
3. La commande série T demande un cycle unique avec pauses de 10 ms et dix surveillances au palier actif. XCLK et RESET_ESP restent bas et PWDN haut. Ces temporisations sont des hypothèses de banc. Obtenir la séquence fournisseur avant connexion de la nappe. Une pause logicielle ne vérifie pas la tension des rails.
4. Bloquer séparément SDA et SCL à chaque palier et mesurer le délai réel entre défaut et isolement. Le délai configuré de 10 ms sur Wire ne garantit pas la durée totale. Refaire avec processeur figé, défaut bref entre deux lectures, lignes humides simulées et rupture du fil de reset. Vérifier l’arrêt manuel et l’absence de reprise avec USB. IN6 reste ouvert.
