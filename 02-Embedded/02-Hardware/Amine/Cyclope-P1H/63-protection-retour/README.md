# H63 · Coupure des alimentations de l’OV3660

**Décision de conception.** Garder H60 comme témoin. Aucune des variantes ci-dessous ne justifie de retirer la protection du cœur ni de lancer le routage. La meilleure piste à instruire pour le cœur seul est le LP5912-1.5 sans rappel PG permanent. Son intérêt dépend de la validation de la protection inverse et de la marge sur la nappe.

[Exigences](exigences.md) · [AMDEC](AMDEC.csv) · [Schéma d’étude](Coeur.pdf) · [Repères](serigraphie.csv) · [Comparatif](budget.csv) · [Modifications envisagées](delta.csv)

## 1. Pourquoi le choix reste ouvert

Les [limites TI du LP5912](https://www.ti.com/lit/ds/symlink/lp5912.pdf) (§7.5 et §8.3) donnent ±3 % pour les deux consignes étudiées, sous VIN ≥ VOUT nominal + 0,5 V et de 1 à 500 mA. Les [18 budgets](marges.csv) reprennent deux résistances de trajet équivalentes et trois tensions à la broche. Ne pas utiliser une ligne dont la condition d’entrée est fausse pour déclarer une conformité.

* Cœur à 80 mA. Sous 1,455 V au départ, 0,294212 Ω consomment 23,54 mV. Il reste **6,46 mV** au-dessus de 1,425 V avant ondulation, transitoires ou retour commun supplémentaire. La limite purement statique est 0,375 Ω. À 3,3 V et 80 mA, la dissipation nominale du régulateur atteint environ 144 mW hors courant propre. Vérifier la température avec le cuivre, la cellule et le boîtier réels.
* IO et analogique à 2,8 V. La précision exigerait 3,30 V à l’entrée. Les points 3,094 et 3,214 V de H62 ne le permettent pas. À 3,40 V et sous les charges étudiées, la marge basse IO reste limitée à environ 12 mV sur le trajet long.
* PG tombe typiquement à 90 % soit 1,35 V pour le cœur, après le franchissement de 1,425 V. La remontée vers 94 % et le délai typique de 140 µs ne prouvent pas la stabilité aval. Sous VIN de 1,6 V, l’état PG est indéfini. Maintenir les contrôles amont, la surveillance aval et l’inhibition indépendante.
* En veille avec V33 présent et EN bas, PG tire R631 vers la masse. Estimation à VOL nul sous 3,3 V pour 10 kΩ, **330 µA**, soit 7,92 mAh par jour. Pour 100 kΩ, 33 µA. Le courant propre à EN bas vaut typiquement 0,2 µA, au maximum 1,5 µA jusqu’à 85 °C dans les conditions TI. Si PG ne sert pas, TI autorise à le laisser libre (§8.3.6). La suppression du rappel est une hypothèse chiffrée, à ne pas confondre avec la feuille d’essai équipée. Ces courants excluent le reste du produit.

## 2. Essais LTspice 26.2.1 à 27 °C

[Huit essais unitaires complets](unites.csv), mesures en V et A. L’indice 0 coupe EN sans perte de source, 1 anticipe la chute de 1 ms, 2 lance les deux fronts ensemble, 3 maintient EN. La charge est résistive. Le rappel PG reste alimenté par une source indépendante pendant ces essais.

| Banc | Régime à 0,95 ms | Résultat |
|---|---|---|
| [1,5 V](unitaireH63.log) | 1,4993 V à environ 80 mA | Cas 0 à 2 éteints à 3,99 ms. Cas 3 revenu à 1,4993 V. EN piloté à 3,3 V peut dépasser VIN local dès la mise en charge et largement en défaut. Essai de contrainte du modèle. |
| [2,8 V](sagH63.log) | 2,7997 V à environ 35 mA | Avec EN maintenu à 1,3 V et VIN abaissé à 1,9 V, la sortie descend à 1,892 V puis remonte à 2,7997 V. Les trois commandes d’arrêt empêchent la remontée. |

Le modèle donne des pointes inverses de 873 et 856 mA dans les deux cas 3. **Ces valeurs ne dimensionnent pas la protection.** LTspice signale un coefficient d’émission de diode de 0,01. La commande REV_CUR du modèle exploite des états internes, VIN et EN sans reproduire explicitement la comparaison directe VOUT > VIN décrite au §8.3.3. La limite statique TI de 150 µA correspond uniquement à VIN = EN = 0 et VOUT = 5,5 V. La décharge interne de 100 Ω typique à EN bas n’établit aucun délai maximal de blocage.

[Balayages partiels](partiels.csv). Huit cas Gear terminés sur 24, dont la chute rapide avec suivi de VIN par EN dans le test 4 et la reprise automatique. Les quinze cas trap terminés sur 24 sont rejetés, car leur tension avant coupure est inférieure à 0,14 mV. Les valeurs de courant de ces lignes sont invalides. Ces deux campagnes se recouvrent. Les fichiers analog et analogique sont des plans de reprise sans résultat attribué.

[Entrée commune](commun.csv). Douze cas terminés sur 24 avant sortie du processus avec code 143. Les essais à 100 kΩ restent à faire. La commutation débute à 2 ms et le seuil du commutateur est franchi 0,5 µs après le début du front, ou 2,5 µs avec retard. Les colonnes de retour indiquent le maximum signé vers l’amont, incluant la décharge de 3 µF pour la source. Une valeur négative indique un courant toujours dirigé vers la charge. Au cas 11, la source ne reçoit aucun courant mesurable au pas d’affichage tandis que la branche IO renvoie 13,21 mA dans le modèle. Ce test force EN depuis une source indépendante. Il sert à distinguer les chemins de courant. Les pointes dépendent du générateur de tension imposé et des parasites modélisés.

Le commutateur simplifié ne simule pas le [LM66100](https://www.ti.com/lit/ds/symlink/lm66100.pdf). Son délai typique de 2 µs dans les conditions de la fiche ne fixe pas un maximum. Le [TPS731](https://www.ti.com/lit/ds/symlink/tps731.pdf) (§6.3.4) demande de maîtriser EN avant perte de source. Écarter ces deux solutions comme preuve de blocage autonome sur chaque rail.

## 3. Implantation et coût

La [feuille KiCad](KiCad/Coeur.kicad_sch) est une étude isolée du cœur. J0 représente la frontière de mesure. U153 reçoit directement V33 dans cette variante. TP27 passe donc de CAM_D_IN à V33 et TP16 suit V15. C155 et C156 de 1 µF restent à qualifier sous polarisation, température et tolérances, avec contrôle de l’ESR. Le pad thermique 7 est à la masse. Les deux ouvertures de pâte couvrent 87,5 % du pad.

[ERC](erc.rpt) sans message. [Projection de placement](etude.svg) sur 42 × 19 mm et quatre couches, quatre passifs 0402, sept repères complets sans noms de signaux. [DRC](drc.rpt) et [second contrôle](drc-020.rpt) sans violation géométrique ni écart de parité. **Onze liaisons non routées**, code 5. La boîte englobante de 152,13 mm² comprend les intervalles du banc. Elle ne représente pas une surface additionnelle sur la carte finale.

[Catalogue JLCPCB](catalogue.csv) avec date et liens par référence. À périmètre H60, remplacer TLV75515P et D481 par U153 avec R631 conserve 114 poses pour 47 codes contre 48. Sans R631, 113 poses et 47 codes, environ 0,64 à 0,90 USD supplémentaires. Les hypothèses à trois LP ou à entrée commune descendent à 112 poses mais n’incluent aucune correction des défauts ouverts. Prix indicatifs hors assemblage. Aucune variante retenue pour fabrication.

## 4. Reproduire et décider

Placer les bibliothèques TI originales à côté des fichiers CIR pour LTspice. Les empreintes SHA-256 concernent les fichiers extraits.

* [SNVMAI8](https://www.ti.com/lit/zip/snvmai8) LP5912_1P5_TRANS.LIB `5ed5cd70656a7c9f215eb257c6b6c95a208dc94472e9211cca845539191081cc`
* [SNVMAI2](https://www.ti.com/lit/zip/snvmai2) LP5912_2P8_TRANS.LIB `d3f5fdb44d3ab63c83c9376c1b89e31fa6d3bc8885bc78c16f6e07dc8fa03a3d`
* Pour triple15.lib et TLV75515P_TRANS.lib, suivre [H62](../62-mesure-camera/README.md).

Exécuter les deux bancs unitaires en mode batch. Pour les trois balayages complémentaires, conserver RAW et LOG ensemble et lancer `python3 partiels.py DOSSIER` afin de reproduire les premiers cas complets. Exécuter `python3 -B controle.py` puis `python3 budget.py` depuis ce dossier. Le script de contrôle vérifie les résultats archivés, y compris les rejets attendus. Pour reproduire la projection temporaire utiliser schema.py puis placement.py avec Python KiCad.

Avant intégration, mesurer les trois tensions sur la nappe avec leur masse locale et les courants de chaque branche en coupure lente et brutale. Vérifier EN au retour de l’USB, caméra inhibée jusqu’au geste B1 valide. Obtenir les limites dynamiques de réinjection et comparer pic, durée et charge intégrée. Conserver les risques ouverts jusque-là.
