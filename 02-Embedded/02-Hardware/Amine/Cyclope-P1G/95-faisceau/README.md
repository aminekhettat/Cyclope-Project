# 95 · Écarter les commandes et quantifier un défaut entre SYS et la masse

**Décision.** Utiliser [Banc90.blend](Banc90.blend) pour poursuivre la conception. Les circuits, les 17 liaisons et le diamètre des fils restent ceux du [lot 94](../94-retrait/README.md). [Banc93](Banc93.blend) reste une comparaison. Aucun des deux assemblages ne peut être porté ou mis en fabrication à ce stade.

## Refaire le trajet avec les élèves

1. Repérer [les fils](cablage.csv) sur les cinq cartes. La broche 1 de J4 fournit SYS au verrou, la 2 assure le retour. La broche 6 est réservée à INH depuis le lot 85.
2. Dans Blender, masquer la coque et chercher les objets 82 J4.1 à 82 J4.6 puis Paire 0 à Paire 3. Ces noms historiques restent identiques entre révisions pour comparer les coordonnées. L’attribut de scène variante identifie le lot 95.
3. Examiner les cinq premiers brins de Ø 0,44 mm à la sortie de J4. L’écart entre axes en Z sur le tronçon central passe de 1 à 1,145 mm. Le début de la remontée en Y se rapproche du coude de sortie. Les arcs se partagent la longueur disponible selon leur angle. Le plus petit [rayon calculé sur les six brins](lignes90.csv) passe de 0,734 à 0,833 mm.
4. Suivre les fils de Ø 0,36 mm des [sondes](sondes90.csv). L’écart axial en Z passe de 0,66 à 0,89 mm. La descente de TEMPA quitte la zone de D1 plus tôt. Le retour B se croise avec la mesure sur deux niveaux différents. Les longueurs suivent les axes sans réserve de soudage ni tolérance de coupe.

## Résultats de collision

|Épreuve sur un assemblage|Lot 94, paire 90|Lot 95, paire 90|Lot 95, paire 93|
|---|---:|---:|---:|
|Un fil à ±0,25 mm, 102 configurations|0|0|0|
|Un fil à ±0,50 mm, 102 configurations|38|20|20|
|Deux fils en opposition à ±0,25 mm sur X, Y ou Z, 816 configurations|11|0|0|
|Deux fils en opposition, toutes les amplitudes de la grille, 5 712 configurations|Voir [témoin](../94-retrait/relatif90.csv)|0|0|
|Déplacements obliques ciblés à ±0,25 mm, 198 configurations|Non mesuré|0|0|

Les valeurs comptent des configurations présentant au moins une intersection de surfaces. Les [essais individuels](passage90b.csv) et [par paires](relatif90.csv) conservent la loi du lot 94. Déplacement nul à moins de 1,5 mm des contacts et complet à partir de 5 mm. Les [jeux](jeux90.csv) sont estimés par distance entre sommets et surfaces dans les deux sens. Les neuf paires à 0,55 mm ou moins subissent chacune [22 essais](oblique90.csv) supplémentaires sur dix diagonales et la direction du plus petit jeu estimé, dans les deux sens.

Le jeu SYS–GND atteint environ 0,542 mm. La plus petite distance estimée reste 0,353 mm entre INH et WDI, près des terminaisons. Le résultat suppose des extrémités fixes. À ±0,50 mm, les contacts résiduels comprennent la cloison, la coque, J1 et U401. Ces essais ne modélisent ni le spectre vibratoire, ni le glissement des soudures, ni les dispersions du montage. Aucun maintien supplémentaire ne peut être validé sans connaître la gaine et la place occupée par le collage. Contrôler le rayon minimal fournisseur, les efforts sur les soudures et le déplacement réel avant de figer les guides.

## Que se passe-t-il si les isolants sont traversés ?

Le [contrôle KiCad](controle.txt) retrouve 42,1 µF sur la carte principale en additionnant C102, C5, C6 et C7, puis 2,3 µF sur le verrou avec C11 et C12. Les [rapports](essais) des deux ensembles ne signalent aucune violation ERC, DRC, de continuité ou de parité. La vérification inclut les codes de la nomenclature. Le stock reste à reconfirmer.

Le [modèle LTspice](court95.cir) place un défaut entre les broches 1 et 2 à l’extrémité du faisceau. Ses 160 cas combinent alimentation 3,2 ou 4,4 V, résistance source 0,12 ou 0,45 Ω, boucle 0,04 ou 0,16 Ω avec 70 nH, capacités à 35 ou 100 %, cinq valeurs de défaut et deux délais de coupure imposés. Les résistances, la charge de 7 kΩ et l’inductance sont des hypothèses. Le courant à 250 µs diffère du calcul résistif de moins de 0,47 %.

- À 50 mΩ de défaut, le modèle atteint 33,6 A en pointe. Le maximum d’énergie dissipée dans les fils sur 2,2 ms passe de 7,20 mJ à 56,08 mJ lorsque la coupure passe de 250 µs à 2 ms.
- À 100 Ω, SYS reste au-dessus de 3,18 V à 250 µs. Une fuite alimentée à 4,4 V peut dissiper près de 0,19 W localement si elle persiste. Un contrôle de tension seul ne suffit pas pour l’écarter.

La [fiche TI du BQ24074](https://www.ti.com/lit/ds/symlink/bq24074.pdf) indique un filtrage de 250 µs pour SC2 en mode supplément, sous conditions. Ces simulations imposent l’ouverture de la source sans reproduire la décision du circuit, la limitation du pack ni ses reprises. Les maxima du [bilan](bilan.txt) proviennent de cas différents. Ils ne donnent pas un courant garanti ni une température. Inspecter le [tableau complet](court.csv) pour comparer à paramètres constants.

**Réception IN51 à IN53.** Sur émulateur protégé et coupon isolé, relever la résistance de boucle, le courant signé, SYS, la tension du verrou et les températures locales. Contrôler le comportement sur batterie simulée, en présence USB et lors du retour de la source. Vérifier la détection des fuites résistives et l’absence de redémarrage sans appui. Après vieillissement et vibration, refaire les mesures d’isolement, les essais de coupure thermique et la vérification d’étanchéité. Ne pas injecter de court-circuit sur une cellule réelle.

## Reproduction

Lancer court95.cir en mode batch dans LTspice 26.2.1, puis exécuter `bash verifier.sh` dans ce dossier avec KiCad 9.0.8, Blender 5.0.1 et Python 3. Le script reconstruit les deux maquettes, les rapports et les tableaux. Les [empreintes des entrées](sources.csv) permettent de retrouver les projets utilisés.
