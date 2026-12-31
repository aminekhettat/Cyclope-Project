# 102 · Un point milieu commun protège-t-il mieux le départ du verrou ?

**Décision de revue** — Conserver ce coupon comme témoin. Une piste supplémentaire de 2,4 mm réduit les refus de démarrage, au prix d’une coupure plus tardive. Le cas 220 du [balayage élargi](coins102.csv) interdit de conclure à la tolérance d’une ouverture.

![Effet de la connexion des points milieux](comparaison.svg)

## Du schéma au cuivre

Sur le [schéma](Depart.pdf) et la [carte](KiCad/Depart.kicad_pro), C4 et C6 sont en parallèle entre PLUS et MIL_A. C5 et C7 sont en parallèle entre MIL_A et MOINS. Les deux groupes de 20 µF en série donnent 10 µF. Une ouverture laisse 10 × 20 / (10 + 20) = 6,67 µF contre 5 µF au [lot 99](../99-redondance/README.md). Un court-circuit laisse 20 µF contre 15 µF. La constante de temps approximative passe alors à 136 Ω × 20 µF = 2,72 ms, avant prise en compte de l’entrée de mesure. Le délai jusqu’au seuil dépend aussi de l’amplitude du courant.

Seul le raccordement des deux points milieux change par rapport au [lot 100](../100-rearmement/README.md). J7 reste au repos, assimilé à un niveau haut dans ces essais. Même [liste de composants](nomenclature.csv), mêmes [12 références JLCPCB](catalogue.csv) avec dates de consultation héritées. Les [contrôles](controle.txt) relisent les broches du circuit imprimé. Le point milieu reste en face avant sans via. [ERC](erc.rpt) et [DRC avec parité](drc.rpt) sans violation. La tolérance à une rupture de piste du point commun reste à tester.

## Lire les résultats LTspice

|Banc|Question|Résultat|
|---|---|---|
|[216 cas appariés](milieu102.csv)|Reste-t-il des blocages sur ouverture de chaque condensateur ?|0 départ refusé sur 32. Sur court-circuit d’un condensateur, 4 détections sur 32 dépassent 5 ms à 100 Ω. Toutes avant 6 ms.|
|[384 combinaisons](coins102.csv)|Que se passe-t-il si la charge, la vitesse de montée et le plafond de courant varient indépendamment ?|Sans panne de filtre, 64 démarrages et 64 détections à 100 Ω avant 5 ms. C4 ouvert, 1 refus sur 64. C4 court-circuité, seulement 44 détections sur 64 avant 5 ms.|
|[96 défauts présents dès le départ](initial102.csv)|La charge en défaut monte-t-elle en tension ?|96 coupures mémorisées à 23 ms. Sous 100 Ω, SYS_V atteint jusqu’à 4,344 V avant coupure. Descente sous 100 mV jusqu’à 7,591 ms après activation effective.|
|[48 défauts de faible résistance](fort102.csv)|Quelle impulsion peut traverser le shunt ?|Sous 50 mΩ, pic simulé de 3,35 A, soit 11,35 W instantanés au maximum et jusqu’à 1,183 mJ sur R1. Les 48 défauts sont mémorisés avant 1 ms.|

Dans les cas 218 et 220, la coupure précède l’injection prévue à 24 ms. Les deux lignes représentent le même démarrage à 4,4 V avec bouton maintenu, C4 ouvert, capacité aval de 5,6 µF, pente de 3,8 V/ms et plafond de 0,9 A. Le modèle atteint 24,13 mV contre un seuil de 1 227,6 Ω × 19,85 µA − 1 mV ≈ 23,37 mV. Le cas 218 est exclu des détections. Conserver ces deux lignes pour la régression.

Les [temps de coupure](temps.csv) expriment en µs le délai depuis le début du défaut ou, pour le démarrage, le premier point au-dessus du seuil ON modélisé de 0,35 ou 1 V. Le premier instant où la mémoire est active et celui où la sortie reste sous 100 mV sont distincts. La colonne delai_def du journal part toujours de 0,35 V et inclut donc une fraction du temps de commande. Les 5 ms sont un repère de comparaison interne. Le critère de sécurité doit découler des mesures thermiques et de la tenue des composants.

## Limites et prochaine décision

- Le [TPS22919, caractéristiques électriques et §8.3.2](https://www.ti.com/lit/ds/symlink/tps22919.pdf) distingue les régimes de limitation selon la tension de sortie. Le modèle fort laisse passer le courant imposé par les résistances jusqu’à 24,003 ms puis le plafonne à 3 A. Cette hypothèse explore une contrainte. Elle ne modélise ni la transition entre régimes, ni le repli thermique, ni l’impédance réelle de la source.
- La [fiche commerciale de R1](https://www.lcsc.com/product-detail/Chip-Resistor-Surface-Mount-UniOhm_1R-1R00-1_C17928.html) indique 250 mW. La comparaison d’une puissance instantanée à cette valeur continue ne décide pas de la survie à une impulsion. Obtenir la courbe de surcharge adaptée et contrôler la dérive de R1 avant toute qualification, risque IN58.
- L’[INA300, §7.4.3](https://www.ti.com/lit/ds/symlink/ina300.pdf) présente l’effet du courant de polarisation sur la mesure filtrée. Le modèle emploie une entrée différentielle de 10 kΩ et un dépassement continu du seuil. Vérifier les fenêtres réelles et le courant du bouton sur émulateur limité, sans cellule. IN55 à IN57 restent ouverts.

## Reproduire

Depuis ce dossier, lancer `python3 banc.py`, exécuter les quatre .cir avec LTspice 26.2.1 en mode batch et conserver les .raw au format binaire standard. Les fichiers .log et [la synthèse](bilan.txt) sont fournis. Exécuter `bash verifier.sh` avec KiCad 9 et pcbnew. Pour recalculer également les temps depuis les .raw avec NumPy, lancer `python3 extraire.py DOSSIER_RAW milieu initial fort coins` puis relancer le contrôle. Le numéro de cas commence à 1 après la ligne d’en-tête de chaque CSV.
