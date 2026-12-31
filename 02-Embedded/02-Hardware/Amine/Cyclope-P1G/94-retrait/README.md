# 94 · Retirer le câble et vérifier les 17 liaisons

**Décision de revue.** Conserver la [paire 90](../90-fronts/README.md) comme référence de banc. La [variante 93](../93-protection/README.md) économise trois positions mais peut renvoyer du courant vers la fiche. Le déclenchement de la protection 90 reste à caractériser. Aucune des deux cartes ne passe en fabrication.

## Reconstituer le banc

Ouvrir [Banc90](Banc90.blend) et la [nomenclature](../90-fronts/ensemble.csv). Associer les préfixes du [plan de câblage](cablage.csv) aux cartes avant de chercher un repère. Lire chaque ligne de gauche à droite pour contrôler la continuité hors tension.

|Carte|Projet KiCad|Quantité|
|---|---|---:|
|Principale|[P90](../90-fronts/KiCad/Marge/Principal.kicad_pro)|1|
|Verrou|[V90](../90-fronts/KiCad/Protege.kicad_pro)|1|
|Touches|[T21](../21-humidite/KiCad/Limite/Touches.kicad_pro)|1|
|Sondes|[S67](../67-plages/Sonde/KiCad/Sonde.kicad_pro)|2|

J4.6 doit rejoindre J1.6 du verrou sur INH. Un verrou antérieur au lot 85 expose ARM. Refuser ce mélange. Vérifier également TP46 vers J6 pour la surveillance de GPIO38. Le [contrôle](controle.txt) confronte les exports électriques, les 34 extrémités et les nomenclatures. Les deux ensembles ont zéro anomalie ERC, DRC, continuité et parité dans les [rapports KiCad](essais). Il reste à vérifier les soudures et le montage réel.

## Distinguer quatre événements

Le [premier modèle](contacts94.cir) fait varier la tension (4,75 ou 5,25 V), la résistance source (0,1 ou 0,5 Ω), l’inductance (0,1 ou 2 µH), la capacité effective (35 ou 100 %) et le courant (100 ou 500 mA). Pour chaque variante et événement, 32 combinaisons. Écart initial maximal de 1,12 mA à 4 µs. Fenêtre de mesure de 5 à 60 µs.

|Événement|Minimum USB5 sur 90|Minimum USB5 sur 93|Interprétation|
|---|---:|---:|---|
|0 · ouverture simple|3,766 V|3,399 V|Pas d’excursion négative dans cette fenêtre|
|1 · deux reprises avant ouverture|3,749 V|3,400 V|Examiner les fronts du 90|
|2 · source forcée à zéro en 100 ns avec câble connecté|−0,858 V|−1,044 V|9 cas sur 32 sous −0,3 V sur 93|
|3 · défaut de 120 mΩ à la prise après séparation|−0,090 V|0,001 V|Sur 93 le modèle laisse repartir jusqu’à 14,1 A vers l’entrée de U2|

Le [BQ24315](https://www.ti.com/lit/ds/symlink/bq24315.pdf) admet un minimum absolu de −0,3 V en entrée et décrit une conduction inverse sans limitation. Le calcul du courant après dépassement des limites sert uniquement à repérer un trajet dangereux. La source idéale peut absorber sans limite. Le modèle du [TVS2200](https://www.ti.com/lit/ds/symlink/tvs2200.pdf) approche la diode négative et le seuil positif. Il ne valide ni le composant sur impulsion réelle ni l’[immunité IEC](../02-esd/README.md).

Pour le [TPS25947](https://www.ti.com/lit/ds/symlink/tps25947.pdf), surveiller la chute de tension en entrée, limitée à 10 V/µs. Sur rebonds, 20 cas sur 32 franchissent ce seuil sur la dérivée brute, aucun après filtrage RC à 100 ns. Sur effondrement forcé, 32 puis 4 cas. La bande passante change fortement le résultat. Les filtres de mesure ne protègent pas la carte. Vérifier au plus près des broches avec une sonde caractérisée.

Le premier modèle suppose une coupure inverse instantanée du 90. Le [second](blocage94.cir) examine 256 cas avec seuil et retard. À 1 µs, VBUS descend jusqu’à 1,944 V contre 3,400 V à 50 ns. Le pic de 14,68 A correspond à la décharge du condensateur aval, charge comprise. Le retard imposé ne représente pas une garantie constructeur. Mesurer simultanément USB5, VBUS, courant signé, SYS, INH et EN sur coupon protégé. Étendre jusqu’à décharge complète puis réinsertion et contrôler l’absence de réveil sans appui. Les modèles ne démontrent ni la tenue en énergie ni l’état du verrou à long terme.

## Encombrement et vibrations

Les fiches Samsung [C36 du 90](https://www.rxelectronics.jp/datasheet/94/CL31B105KBHNNNE.pdf), [C36 du 93](https://media.digikey.com/pdf/Data%20Sheets/Samsung%20PDFs/CL31B225KBHNNNE_SpecSheet.pdf) et [C40](https://media.digikey.com/pdf/Data%20Sheets/Samsung%20PDFs/CL31B475KBHNNNE_Spec.pdf) conduisent à réserver 3,40 × 1,80 × 1,90 mm avec 0,10 mm de brasure supposée. Les fils du verrou (Ø 0,44 mm) contournent C36. Les deux paires de sondes (Ø 0,36 mm) évitent le flanc et D1.

Chaque maquette subit 17 contrôles nominaux puis 306 déplacements, un fil à la fois sur trois axes dans les deux sens. Déplacement nul dans les premiers 1,5 mm autour des contacts et complet dès 5 mm. Le test recherche les intersections de surfaces.

|Maquette|Nominal|±0,10 mm|±0,25 mm|±0,50 mm|
|---|---:|---:|---:|---:|
|[90 initiale](passage90a.csv)|0|0|12|38|
|[90 corrigée](passage90b.csv)|0|0|0|38|
|[93 initiale](passage93a.csv)|0|0|13|39|
|[93 corrigée](passage93b.csv)|0|0|0|38|

Chaque valeur compte des configurations avec contact parasite. Le [rayon minimal du verrou](lignes90.csv) descend à 0,734 mm. Confirmer le rayon admissible du conducteur et prévoir le maintien des [sondes](sondes90.csv). Le test ignore les mouvements simultanés, la raideur, les résonances et l’usure. IN51 reste ouvert. Mesurer les excursions, surveiller les coupures intermittentes et contrôler l’isolement puis l’étanchéité après vibrations.

## Rejouer

Depuis ce dossier, lancer les deux fichiers .cir dans LTspice 26.2.1 en mode batch pour produire leurs .log, puis exécuter `bash verifier.sh` avec KiCad 9.0.8, Blender 5.0.1 et Python 3. Le script régénère les rapports et maquettes corrigées. Consulter le [bilan](bilan.txt), les [contacts](contacts.csv), les [retards](blocage.csv) et les [empreintes des entrées](sources.csv).
