# 108 · Limites de conception obligatoires

À partir de ce jalon, appliquer ces deux règles à chaque PCB de Cyclope, cartes d’essai incluses.

- Quatre couches de cuivre au maximum. Toute couche cuivre activée compte même si elle est vide.
- Formats impériaux de 0402 à 1206 inclus pour les composants utilisant cette série. 0402, 0603, 0805 et 1206 sont admis. Un 0201 impérial est exclu même si son suffixe métrique indique 0603. Un format non reconnu doit être vérifié avant acceptation.

Les connecteurs, circuits intégrés et composants à boîtier constructeur distinct conservent leurs désignations propres. Par exemple, L1 utilise l’empreinte DFE201610P_B. Vérifier ses dimensions sur plan constructeur. La série impériale seule ne couvre pas la capacité d’assemblage des autres familles.

## Inventaire de référence à la sortie du lot 107

[114 fichiers PCB](cartes.csv), dont des variantes historiques et des témoins, et [détail par empreinte](formats.csv). 20 cartes à deux couches et 36 à quatre passent ces deux filtres. Les 12 cartes à six et 46 à huit sont écartées. Trois des cartes à huit couches comportent également du 0201.

|Carte ou variante|Couches|Écart et décision|
|---|---:|---|
|Principales 90 et 107|8|Reprendre le routage sur quatre couches. Conserver comme références de comparaison uniquement|
|91|8|C43 en 0201. Pour cette fonction, étudier la référence 330 pF 0402 de C41 après vérification des caractéristiques|
|92|8|D6 en 0201. Variante déjà écartée, aucune réutilisation en l’état|
|96|8|R301 en 0201. Garder la 1,5 kΩ en 0402 du témoin 90 si cette fonction est reprise|
|Verrou 90|4|Conforme à ces deux contraintes|
|Touches 21 Limite et sondes 67|2|Conformes à ces deux contraintes|
|Coupons 100 et 102|2|Conformes à ces deux contraintes|

Ce contrôle ne qualifie ni le routage ni la fabrication. Les anciennes simulations d’impédance et de chute de tension sur huit couches ne démontrent rien sur la carte à quatre couches. Refaire le calcul de l’empilage, des références de masse, de la distribution des alimentations et du bus caméra.

## Contrôle à lancer avant chaque décision

Depuis ce dossier, avec Python 3 et pcbnew de KiCad 9, lancer `python3 verifier.py chemin/Carte.kicad_pcb`. Le code de sortie est non nul en cas d’écart. Plusieurs cartes peuvent être passées ensemble. Le contrôle porte sur les couches et les noms des empreintes du fichier PCB. Comparer aussi les codes fabricant et LCSC lors de toute substitution. L’option `--inventaire` régénère les tableaux sur les dossiers P1G présents, y compris les archives rejetées. Elle ne sert pas à autoriser une fabrication.
