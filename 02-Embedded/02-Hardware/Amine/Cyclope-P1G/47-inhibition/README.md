# 47 · Raccorder la commande d’inhibition de charge

**Base pour la suite** — [Projet Fenetre](KiCad/Fenetre/Principal.kicad_pro). GATE est raccordée. Il reste 14 connexions ouvertes. Ne pas fabriquer ni charger de cellule sur cette version. Les résultats décrivent les niveaux de commande, pas le courant réellement accepté par une cellule.

## Du besoin à la mesure

La charge doit rester interdite hors de la plage de température du pack. Les deux sorties à drain ouvert du [LM393LV](https://www.ti.com/lit/ds/symlink/lm393lv.pdf) partagent BLOCK. Quand la tension de sonde TS sort de la fenêtre, une sortie décharge C105 à travers R120. Q101 cesse de conduire, R101 tire CE_N vers SYS et demande l’arrêt de la charge. Le [BQ24074](https://www.ti.com/lit/ds/symlink/bq24074.pdf) possède son propre contrôle de TS. Les deux voies dépendent de la même sonde. Une CTN décollée peut les tromper simultanément.

Le [banc thermique](thermique47.cir) fait varier VBUS de 4,4 à 5,25 V, SYS de 3 à 4,4 V, le seuil de Q101 de 1 à 2,5 V et la capacité effective de C105 de 50 à 120 %. Les [264 calculs](thermique47.csv) utilisent des interrupteurs simplifiés et TS imposée. Les seuils nominaux de 0,422 et 1,808 V viennent du diviseur alimenté par U104. Voir les [tolérances du lot 09](../09-temperature/README.md). CE_N ≤ 0,4 V signifie autorisation et CE_N ≥ 1,4 V inhibition. Une valeur intermédiaire au démarrage reste indéterminée.

|Cas|Stimulus|Observation sur 24 combinaisons par cas|
|---|---|---|
|0|TS à 0,75 V|24 autorisations à 245 ms. Aucune pendant les dix premières millisecondes.|
|1 et 2|TS à 0,32 ou 1,95 V|24 inhibitions par cas à 245 et 445 ms.|
|3 et 4|TS nulle ou établie après 100 ms|Inhibition persistante si TS reste nulle. Reprise dans les 24 cas avec polarisation retardée.|
|5|TS passe de 0,75 à 0,32 V à 250 ms|24 inhibitions à 275 ms. Durée cumulée maximale encore sous 0,4 V après le front de 8,89 ms.|
|6 et 7|R120 ou sortie de comparateur ouverte à chaud|24 autorisations à tort par cas à 445 ms.|
|8 et 9|Q101 en court-circuit ou R101 ouverte à chaud|24 autorisations à tort dès l’insertion par cas.|
|10|Fuite 10 kΩ de VBUS vers GATE puis échauffement|4 échecs d’inhibition à 445 ms. Le niveau de grille atteint 1,125 V.|

Le champ risque du fichier CSV mesure le temps sous 0,4 V entre 250,01 et 445 ms. Cette durée inclut la marche normale pour les cas 0 et 4. Les essais ne prédisent ni la chronologie de démarrage interne des circuits ni la sécurité du pack.

## Risques à instruire avant essai porté

- **IN11** — TI indique un rappel interne vers la masse d’environ 285 kΩ sur CE. Ouvrir R101 peut ainsi maintenir la demande de charge. Prévoir un rappel indépendant puis vérifier la coupure du chemin commun. Un second rappel ne traite pas le court-circuit de Q101.
- **IN12** — Vérifier expérimentalement si la polarisation de TS existe lorsque CE_N est haut. En son absence, l’interdiction peut s’entretenir indéfiniment. Le cas 3 teste cette hypothèse. Il ne prouve pas ce comportement du BQ24074.
- **TH1 et TH2** — Sur source limitée et émulateur de batterie, acquérir TS, BLOCK, GATE, CE_N, SYS et le courant de charge. Injecter les ruptures séparément, vérifier la réaction du chargeur puis la barrière indépendante du pack. Conserver les risques ouverts dans le [registre](../20-reception/preuves.csv).

## Conséquences du routage

La nouvelle piste sur B.Cu porte le cuivre de GATE de 15,67 à 21,29 mm sans via supplémentaire. SYS rejoint C6 en passant par la plage SYS de R101. La largeur reste de 0,24 mm. Les [64 simulations de SYS](sys47.csv) isolent le trajet depuis le via (110,05 mm / 70,35 mm) jusqu’au centre de C6.1. La longueur sur axes passe de 7,37 à 4,20 mm. La longueur totale de toutes les branches SYS passe de 48,03 à 45,04 mm.

|Indicateur local, extrême sur 32 cas|Lot 46|Lot 47|
|---|---:|---:|
|Chute résistive à 35 µs|54,7 mV|31,2 mV|
|Puissance dans le tronçon à 35 µs|82,0 mW|46,8 mW|
|Minimum simulé au nœud C6|3,194 V|3,217 V|

Le [modèle local](sys47.cir) suppose une source de 3,4 V et 0,1 Ω, une épaisseur de cuivre de 18 ou 35 µm, une résistivité nominale ou majorée de 24 %, 0,7 nH/mm et une charge de 0,5 ou 1,5 A. Refaire le calcul sur l’ensemble de la boucle, avec plans et convertisseur à découpage. Contrôler le brasage de R101 et le retour de C6 après déplacement du via de masse.

Le déplacement du via USB_DM allonge le [chemin](chemins.csv) de 0,205 mm. Dans les [72 comparaisons](donnees47.csv) fondées sur les hypothèses du [lot 46](../46-configuration/README.md), l’écart maximal entre voies passe de 36,17 à 37,29 ps en A et de 59,41 à 60,68 ps en B. La dissymétrie reste à corriger. Les enveloppes [Blender](Cyclope-Fenetre.blend) ne signalent que le contact attendu avec la réserve thermique. Aucun changement de composant ni de position des corps.

## Vérification et reproduction

[ERC](Fenetre-erc.rpt), [DRC et parité](Fenetre-drc.rpt) sous KiCad 9.0.8 donnent zéro violation géométrique ou de parité. Le [contrôle](controle.py) vérifie explicitement les deux comparateurs, R120, les nœuds TS, CE_N et SYS et les interfaces antérieures. Pour reconstruire dans un dossier vide puis analyser les cartes archivées, lancer depuis ce dossier les commandes suivantes.

```bash
d=$(mktemp -d)
bash verifier.sh "$d"
python3 controle.py
python3 mesurer.py
python3 chemins.py
python3 enveloppes.py
blender -b ../24-detrompage/Cyclope-Verrou.blend --python-exit-code 1 --python assemblage.py
```

Lancer les trois fichiers .cir dans LTspice en mode batch et exécuter python3 essais.py. Mettre à jour les longueurs dans les bancs après toute modification du tracé.
