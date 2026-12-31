# H13 · Jauge et télémétrie de la variante B

**Recommandation pour le banc.** Garder un seul bus de gestion à 90 kHz, deux rappels de 2,2 kΩ vers V33 commuté et aucune liaison de réveil depuis la jauge. Ne pas utiliser PG comme seule preuve de décharge. Le fonctionnement sans pack et les courants de retour à l’arrêt ne sont pas qualifiés. Cette variante reste séparée de l’AXP2101.

[Schéma KiCad](KiCad/Charge.kicad_sch) · [PDF](Charge.pdf) · [Nomenclature](nomenclature.csv) · [Synthèse](bilan.txt) · [Code C](batterie.c) · [AMDEC](AMDEC.csv) · [Comparaison monocarte](../19-monocarte/README.md)

## 1. Allocation matérielle

La [fiche MAX17048](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX17048-MAX17049.pdf) indique en TDFN les broches 1 CTG, 4 GND, 6 QSTRT inutilisé et plage exposée à la masse. Relier 2 CELL et 3 VDD au positif protégé. La broche 2 est sans connexion interne sur cette version. La mesure passe par VDD. C102 de 100 nF près de 3, retour court vers 4. ALRT 5 reste libre pour éviter un chemin de réveil. SCL 7 et SDA 8 rejoignent U91.13 et U91.12. Reprendre BAT en mesure séparée au connecteur, hors chemin de courant et loin de SW. Contrôler la chute du faisceau sous radio et en charge.

- U4.24 GPIO47 SDA et U4.25 GPIO48 SCL sur [ESP32-S3-WROOM-1-N16R8](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf). Vérifier le domaine VDD_SPI à 3,3 V sur la référence livrée. Rejeter une substitution à 1,8 V sans nouvelle étude. TP18 et TP19 pour la sonde. R12 et R13 uniques. Le SCCB de la caméra garde ses propres GPIO et son DOVDD commuté [H16](../16-dvp/README.md).
- [Relevé JLCPCB H19](../19-monocarte/catalogue.csv), MAX17048G+T10 C2682616 et C102 C1525. Surcoût de la jauge seule 1,1269 à 1,9157 USD pour deux poses, sans doubler les rappels. Environ 10,64 mm² de rectangles. Courant typique 23 µA actif, 4 µA en hibernation avec comparateur de reset, soit 0,096 mAh par jour dans ce dernier état. Hors chargeur, pack et fuites. L’AXP2101 intègre la jauge, sous réserve de confirmer le profil usine [H02](../02-axp/README.md).
- [Banc de placement KiCad](implantation.txt), 19 composants, 14 codes, 68 broches reliées vérifiées dans la netlist y compris les ports virtuels. [ERC](erc.rpt) zéro erreur et avertissement. [DRC](drc.rpt) zéro violation géométrique, zéro écart de parité et **41 connexions à réaliser**. Code de sortie 5 attendu sur cette projection temporaire monocarte quatre couches de 42 × 19 mm. Ni carte auxiliaire, ni validation du routage, ni levée du conflit mécanique [H20](../20-module/README.md). C102 à 1,83 mm de VDD et 1,44 de GND de centre à centre. À rapprocher selon le retour réel.

## 2. Marges du bus

Les [limites TI](https://www.ti.com/lit/ds/symlink/bq25628.pdf) donnent VIL ≤0,42 V et VIH ≥0,78 V. La jauge demande ≤0,50 V et ≥1,40 V. Pour l’[ESP32-S3](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf) retenir 0,25 et 0,75 fois VDD. La sortie de la jauge est spécifiée à 0,40 V sous 4 mA, seulement 20 mV sous le seuil bas du chargeur. Le BQ donne 0,30 V sous 5 mA à la condition indiquée de 1,2 V. Le VOL de l’ESP est donné à haute impédance. Ces chiffres ne garantissent pas la marge en présence de rebond de masse. À 3,6 V et 2,2 kΩ −1 %, courant maximal théorique 1,65 mA par ligne basse. Une ligne maintenue basse peut ainsi coûter bien plus que la jauge.

[288 simulations](busH13.csv) de ligne à 3,0 / 3,3 / 3,6 V, fuite 2 µA, capacité 65 à 400 pF, tolérance des rappels couplée à la tension. Le modèle comportemental du drain est limité à 4 mA. Contrôle 30–70 % par calcul RC et par LTspice. La jauge spécifie 20 + 0,1 C en ns au minimum et 300 ns au maximum pour **les deux fronts**, C en pF. Capacité d’entrée indiquée jusqu’à 60 pF. Les critères de ce banc sont partiels.

|Rappel|Essais satisfaisant niveaux et fronts sur 72|
|---|---:|
|1,5 kΩ|53|
|2,2 kΩ|39|
|4,7 kΩ|4|
|10 kΩ|0|

À 2,2 kΩ, les neuf points par capacité passent pour 85, 120 et 150 pF. À 150 pF la montée atteint 283 ns, à 160 pF 302 ns. Viser 85 à 120 pF mesurés en incluant TVS éventuelles, sonde, chargeur, ESP et cuivre. Le 1,5 kΩ tolère davantage de capacité au prix de 47 % de courant supplémentaire. [64 sensibilités](frontsH13.csv) montrent le risque opposé, aucune des 16 descentes du modèle à 28 mA ne passe. Mesurer les fronts de chacun des trois émetteurs et régler le courant de sortie ESP. Ne pas charger artificiellement le bus avant mesures.

**Temporisation.** TI §8.5.1 impose 90 µs entre START successifs en faible consommation, aussi après NACK. À 400 kHz, appliquer au moins 68 µs de bus libre ou de préparation d’un START répété. [216 calculs](departs.csv) de 9, 18 ou 27 cycles et pauses de 2 à 100 µs, cadence nominale ±10 % par hypothèse. Pour une cible de 90 kHz et une pause de 5 µs, intervalle minimal 95,91 µs sur 18 cas. À 100 kHz et +10 %, 86,82 µs après neuf cycles et 5 µs. Appliquer le délai aussi aux transactions vers la jauge. Sérialiser les deux pilotes, attendre au moins 100 µs avant reprise sur erreur ou START avorté et vérifier les séquences répétées à l’analyseur. La réduction de fréquence ne corrige pas un front trop rapide.

## 3. Arrêt et pertes de source

[90 essais de retour](arretH13.csv) sous hypothèses de diodes à 0,3 V, sources parasites de 0 à 5 µA par fil et charge résiduelle de 1 kΩ à 1 MΩ. Une polarisation BAT est rejetée, le rail ESP peut atteindre 3,91 V. Même avec rappels V33, une injection imposée de 5 µA par fil peut porter ce rail flottant à 1,96 V en dix secondes dans ce banc sans pont FB. Sans pack, un clamp fictif vers BAT peut y créer 3,01 V à vide ou injecter 2,67 mA sur BAT forcé bas. Aucune de ces valeurs ne prouve la présence d’un clamp réel. La tolérance de tension des entrées ne garantit pas Ioff. BAT 2,1 V est hors plage de fonctionnement de la jauge 2,5 à 4,5 V. **Ni une tension BAT ni un ACK ne prouvent la présence du pack.**

[48 essais de décharge](vidangeH13.csv) et [108 essais PG](pgH13.csv) à V33 initial 3,3 V, 20 à 88 µF, pont FB 56,56 kΩ + 10,01 kΩ, 0,6 µA imposé en plus des deux fils. Le [TPS63802](https://www.ti.com/lit/ds/symlink/tps63802.pdf) table 9-1 commande PG bas si EN est bas et VIN au-dessus de UVLO_F. Aucune garantie de décharge si la source disparaît. Sa limite VOL de 0,4 V à 1 mA ne garantit pas une résistance de 50 Ω.

|Chemin|V33 maximal à 5 s|V33 maximal à 44,99 s|
|---|---:|---:|
|R11 P1E 100 kΩ, PG 50 Ω|1,123|0,425|
|R11 10 kΩ, PG 50 Ω|0,098|0,093|
|R11 10 kΩ, modèle à seuil 0,40 V|0,445|0,440|
|PG ouvert, pont FB seul|1,811|0,707|
|Résistance permanente 10 kΩ indépendante de PG|0,098|0,093|

Une résistance indépendante de 10 kΩ coûte 330 µA et 1,09 mW sous 3,3 V. Une réduction de R11 à 10 kΩ ne lui est pas équivalente. Coupure active, maintien de CHIP_PU bas et inhibition du redémarrage restent à tester avec [H12](../12-verrou/README.md) et les retours DVP [H17](../17-coupure/README.md). Aucun changement de R11 dans la BOM. Ces bancs ne modélisent ni tous les GPIO, ni le démarrage de l’ESP, ni le comportement interne des deux circuits. Aucun modèle constructeur de leur protocole ou de leur courant hors tension n’est utilisé.

## 4. Contrat logiciel proposé

[Décodeur C11](batterie.h) et [essais sur hôte](test.c). Aucun pilote ni firmware flashé. Réserver les annonces au produit déjà allumé. Le décodeur ne pilote ni charge ni verrou.

1. Lire MAX à l’adresse 7 bits 0x36, mots fort d’abord, VCELL 0x02 en unités de 78,125 µV, SOC 0x04 en 1/256 %. Maintenir MODE.EnSleep à zéro pour suivre la charge si les deux lignes tombent à zéro. L’hibernation automatique peut espacer les mises à jour de 45 s. Vérifier la compensation thermique, le modèle de cellule, le reset et la convergence avant de déclarer la jauge valide. La limite logicielle de 2 s porte sur la fraîcheur de la **lecture** et non de la conversion de jauge.
2. Lire BQ25628 à 0x6A. Encadrer la conversion par deux lectures cohérentes des champs d’état utiles en excluant les bits de progression ADC. Le pilote doit fournir les indicateurs de validité, de présence pack indépendante, d’âge monotone et de conversion neuve. Au démarrage, après perte I²C ou transition de source les laisser faux. Ne pas conserver une annonce ancienne.
3. Vérifier 0x16 EN_CHG et HIZ, 0x27 bit 6 à zéro, lancer un cycle unique 0x26 bits 7 et 6 à un, vérifier le début puis ADC_DONE_STAT dans 0x1D et la retombée de ADC_EN. Délai borné à définir selon les canaux activés. Sur batterie seule sous 3,2 V, TS_ADC actif peut empêcher la conversion. Ne jamais désactiver la protection TS pour obtenir une donnée.
4. IBAT 0x2A, faible d’abord, champ signé 15 à 2, pas 4 mA. Rejeter 0x8000, les valeurs incohérentes et les mesures périmées. En mode direct, la mesure ne peut pas indiquer un courant négatif même si le pack assiste le système. La phase de charge ne prouve donc pas un gain net. Les codes 0x1E distinguent absence de source qualifiée, source inconnue et OTG interdit. CHG_STAT 00 signifie inactif **ou** terminé. Ne jamais annoncer une charge achevée sur cet indice ni confondre 100 % estimé et terminaison. Le décodeur remonte les zones TS et limitations. TS=1 sur batterie seule peut indiquer une polarisation absente. Ne pas en déduire une température fiable.
5. Plage d’affichage de prototype 2,50 à 4,35 V, SOC 0 à 100 %. Elle n’autorise aucune tension de charge. [Résultats](tests.txt) sur 65 536 mots pour chaque grandeur et 65 536 couples état/défaut, plus contrôles ciblés. Ces essais excluent le transport, le son, les mesures réelles et la reconnaissance d’un pack absent.

## Reproduction

Lancer les cinq fichiers .cir dans LTspice 26.2.1 en mode batch et conserver les journaux avec fins de ligne LF. Depuis H13, lancer `bash verifier.sh` pour les 598 simulations relues, les calculs, les tests C et la concordance H19. Avec KiCad 9.0.8 et pcbnew, exécuter `python3 schema.py` puis `python3 placement.py` sur copie de travail. Le PCB temporaire ne sert qu’au contrôle de placement. Les empreintes et le projet restent disponibles dans KiCad.
