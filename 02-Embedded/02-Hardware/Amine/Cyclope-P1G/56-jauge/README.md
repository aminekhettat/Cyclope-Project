# 56 · Mesurer le courant net du pack

**Retenir la BQ27421-G1A pour une comparaison sur émulateur.** Sa mesure intégrée donne accès au sens du courant qui manquait au [lot 55](../55-telemetrie/README.md). La carte principale 55 conserve sa MAX17048. Le présent circuit est une carte d'essai de 24 × 18 mm, indépendante de la mécanique du produit. Aucun branchement à une cellule, aucune commande de fabrication et aucun essai porté à ce stade.

[Schéma](Jauge.pdf) · [KiCad](KiCad/Jauge.kicad_pro) · [Nomenclature](nomenclature.csv) · [Catalogue](catalogue.csv) · [Mesures LTspice](bilan.txt) · [Banc ESP32-S3](BancCourant/BancCourant.ino)

![Vue KiCad du cuivre et des plages de la carte nue](Cuivre.png)

## 1. Pourquoi changer de jauge

|Choix|Avantage|Limite|
|---|---|---|
|[MAX17048](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX17048-MAX17049.pdf) du lot 55|Pas de chute ajoutée dans la liaison du pack. Courant de veille prolongée de quelques µA.|Ne mesure pas le courant signé. CHG_N peut rester bas pendant une suspension thermique du chargeur.|
|[BQ27421YZFR-G1A](https://jlcpcb.com/partdetail/C139621) étudiée|Résistance intégrée de 7 mΩ typiques, compatible avec une cellule 4,2 V sous réserve de la chimie. Un seul circuit pour tension, niveau et courant moyen.|Reprise de la configuration en RAM, deux billes de puissance en série avec la cellule et boîtier à contrôler par radiographie.|
|[MAX17261METD+T](https://jlcpcb.com/partdetail/C5117604)|Autre famille de jauges examinée pour l'approvisionnement.|Indiquée indisponible lors du relevé. Écartée avant conception.|

Le [relevé JLCPCB](catalogue.csv) confirme les références exactes et une indication de stock pour les sept composants du banc. Somme des prix unitaires par paliers de 1,53 à 2,44 USD hors carte, assemblage, contrôles et frais. La jauge seule est affichée entre 1,52 et 2,42 USD, contre 1,13 à 1,91 USD pour la MAX17048. Ce relevé ne garantit aucune quantité à la commande.

La [fiche TI, §7 et §11](https://www.ti.com/lit/ds/symlink/bq27421-g1.pdf) donne 93 µA typiques en fonctionnement, 21 µA en sommeil et 9 µA en hibernation. Cela représente 0,186 mAh sur deux heures en fonctionnement ou 6,48 mAh en trente jours d'hibernation continue. La valeur de 0,6 µA en arrêt commandé n'est pas retenue dans le budget. Le réveil par GPOUT n'est pas câblé au microcontrôleur. Mesurer la consommation au repos avec V33 coupé et sur le bus réel. Ce calcul ne valide pas les deux heures d'autonomie.

## 2. Chemin de puissance à respecter

Sur émulateur, J1 PACK rejoint C3 de la jauge. Le courant traverse la résistance interne vers C2 SRX puis J2. **J2 correspond aux broches BAT du chargeur**, jamais à sa sortie SYS ou au 5 V USB. J3 est la masse commune du banc. Les désignations J1 à J5 ne s'appliquent qu'à cette carte. La sonde de température reste indépendante de BIN et va directement au BQ24074. R2 simule un pack installé. BIN ne peut donc pas prouver la présence du pack.

Sur une future intégration, scinder le plan BAT entre le connecteur batterie et U101. Conserver C103 côté chargeur et placer le condensateur BAT de la jauge côté pack. Une liaison cuivre parallèle fausserait le courant. Ne pas monter ce circuit en parallèle de la liaison BAT existante de 55. Vérifier la tension au connecteur, à la jauge et aux bornes de U101 par mesures séparées. La coupure de charge et la protection thermique restent matérielles et indépendantes de cette télémétrie.

## 3. F1 et F2 · Chute de tension et routage

Les variantes [initiale](initial-drc.rpt) et [retenue](drc.rpt) passent le contrôle de règles, la continuité et la parité sous KiCad 9.0.8. L'[ERC](erc.rpt) est sans erreur. Deux contrôles distincts vérifient les 26 broches, les neuf billes au pas de 0,5 mm et la correspondance avec le cuivre. B2 est la masse fonctionnelle. Une liaison de surface la relie à C1 de U1 conformément au conseil TI. Aucun via sur les pistes de puissance.

|Calcul sur le cuivre|Initial|Retenu|
|---|---:|---:|
|Somme longueur / largeur sur PACK et SRX|27,157|20,701|
|Résistance à 20 °C, 35 µm|13,38 mΩ|10,20 mΩ|
|Résistance à 70 °C, 25 µm|22,41 mΩ|17,08 mΩ|
|Chute simulée maximale, jauge de 7 mΩ incluse|44,11 mV|36,12 mV|

La réduction de 23,8 % de la résistance estimée du cuivre provient de sorties de billes raccourcies et élargies à 0,22 mm puis de pistes allant jusqu'à 1,6 mm. Le calcul par carrés suppose des pistes rectangulaires et néglige l'étalement dans les plages, les soudures et le faisceau. Les [16 cas initiaux](initial56.csv) et [16 cas finaux](cuivre56.csv) reprennent séparément les résistances des deux côtés. Le minimum final côté chargeur descend à 2,789 V avec une source de 3,2 V et une résistance interne de 250 mΩ. Vérifier le décrochage de la conversion et le maintien du verrou sous batterie faible.

Les [capacités JLCPCB](https://jlcpcb.com/capabilities/pcb-capabilities) imposent une finition ENIG dans la plage de diamètres BGA de 0,20 à 0,25 mm. Les plages de cuivre sont de 0,245 mm. La classe du circuit est réglée à 0,15 mm, les vias traversants à 0,60/0,30 mm. Faire confirmer l'ouverture de pochoir, la pose, le contrôle des billes et la tenue aux vibrations avant commande. L'empreinte KiCad utilise une ouverture de pâte circulaire alors que l'exemple de pochoir TI présente des carrés arrondis. C1 de 2,2 µF et C2 de 1 µF doivent conserver respectivement au moins 1 µF et 0,47 µF effectifs. Vérifier la polarisation continue, la température et l'écart à la préférence TI pour une tolérance de 5 %.

## 4. F8 · Courant moyen et message à l'utilisateur

Exemple calculé sur une seconde avec des appels de 1,5 A pendant 20 ms toutes les 100 ms et une source constante de 270 mA. Entre les appels, 270 mA entrent dans le pack. En moyenne, le courant vaut 270 − 1 500 × 0,20 = **−30 mA**. La batterie se décharge malgré la présence de la source.

Dans [216 profils](courant56.csv), 60 présentent cette inversion de signe entre le point à 990 ms et la moyenne sur une seconde, avec une zone indécise de ±20 mA. Les profils sont artificiels. Le générateur impose le courant disponible et les impulsions, sans modéliser la régulation du chargeur. Une première intégration numérique indique 13,56 mV de crête. Les [216 reprises avec Gear](gear56.csv) donnent 12,62 mV et les [24 fronts à pas de 50 ns](front56.csv) 12,60 mV, cohérents avec 1,5 A × 8,4 mΩ. La dispersion de ±20 % du shunt est exploratoire. Les pertes moyennes maximales du shunt atteignent 9,45 mW et le courant efficace 1,061 A. TI indique une plage de conversion de ±25 mV et 2 A efficaces de longue durée jusqu'à 85 °C. Ces calculs ne représentent ni les courts-circuits ni les caractéristiques garanties de toute la carte.

La [documentation technique TI, §4.4 et §4.9](https://www.ti.com/lit/ug/sluuac5/sluuac5.pdf) décrit une moyenne sur une seconde en mode normal. Le [lecteur](BancCourant/jauge.h) exige trois mesures cohérentes espacées de 1 à 1,8 s et rejette les transitions, les défauts de lecture, la configuration en cours, la réinitialisation et les indicateurs thermiques. La bande de ±20 mA est un choix de banc. Un courant nul ne prouve pas une charge terminée. Une mesure répétée peut être ancienne en mode sommeil. Ne pas utiliser ce filtre pour une protection rapide ou une annonce utilisateur définitive.

Le programme ne modifie aucun registre de configuration. Après un reset, ITPOR peut donc laisser la mesure non qualifiée. Avant intégration, programmer et relire le profil de la cellule retenue, notamment capacité, énergie, tension de fin de décharge et courant de terminaison. Vérifier le sens, l'ordre des octets et le décalage sur une mesure étalon bidirectionnelle. Les [tests hôtes](test.txt) couvrent les 65 536 mots signés et le filtre. La [compilation ESP32-S3](compilation.txt) est réussie. Aucun flash et aucune acquisition réelle. La liaison avec l'application vocale reste à réaliser.

## 5. F8 et F9 · Bus à éprouver

Le banc attend un hôte 3,3 V avec rappels de 2,2 kΩ. J4 va vers GPIO47 et J5 vers GPIO48. Deux résistances de 1 MΩ limitent le flottement hors alimentation hôte. Le programme utilise l'adresse 7 bits 0x55 à 100 kHz et espace les transactions de 100 µs pour respecter les 66 µs minimaux.

La limite de montée de TI est de 300 ns même à 100 kHz. Les [180 cas](bus56.csv) passent tous à 30 et 100 pF avec un maximum de 270 ns à 100 pF. Aucun ne passe à 200, 400 ou 600 pF. La capacité inclut carte, hôte, connectique et sonde. Mesurer SDA et SCL séparément, temps de descente compris. Contrôler les retours parasites quand V33 est absent, les erreurs en radio et la récupération après une transaction interrompue.

## 6. Reproduction

Dans ce dossier, utiliser KiCad 9 avec les bibliothèques standard, pcbnew, Python, g++ et Arduino ESP32 4.0.0. Le premier script reconstruit uniquement le témoin dans un dossier temporaire. Le deuxième génère la carte retenue. Lancer les six fichiers .cir dans LTspice avant essais.py pour renouveler les journaux.

```bash
bash comparer.sh
bash verifier.sh
python3 essais.py
bash tester.sh
bash compiler.sh
```

Conserver pour la réception les courbes de courant et tension synchronisées, les états PG et CHG, la lecture brute I²C et sa date, le profil chargé, la température, la version du pack et les incertitudes de l'instrumentation. Les risques de télémétrie du lot 55 restent ouverts.
