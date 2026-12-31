# 82 · Relier physiquement la principale au verrou

**Maquette de banc.** Le [fichier Blender](Cyclope-Liaison.blend) complète le verrou 80 et la principale 77 avec les six fils J4 vers J1. Le verrou 81 est exclu à cause des [reprises après refroidissement](../81-voies/README.md). Les cartes et la [nomenclature électronique](../80-effacement/ensemble.csv) restent inchangées. Fils, maintien, isolant et soudure restent à spécifier.

## Montage et détrompage

Regarder les deux cartes côté pastilles avant de souder. J4 est au dos de la principale et J1 en face avant du verrou. Ne pas confondre J1 du verrou avec la prise USB de la principale ou la rangée de la carte de touches. Utiliser le [tableau de câblage extrait du cuivre](liaisons.csv). La distance entre broches varie à cause des emplacements volontairement vacants.

|Broche aux deux extrémités|Signal|Couleur dans la maquette|Rôle|
|---|---|---|---|
|1|SYS|Rouge|Alimenter le verrou même à l’arrêt|
|2|GND|Gris foncé|Référence commune|
|3|MR_N|Ocre|Demander l’arrêt à distance|
|4|PB|Bleu|Lire le bouton|
|5|RUN_EN vers EN|Vert|Autoriser le convertisseur|
|6|ARM|Violet|Reporter l’armement|

Les [axes](axes.csv) donnent les sommets avant arrondi. Les [longueurs après arrondi](passage.csv) vont de 31,95 à 35,49 mm. Prévoir séparément les extrémités dénudées, la prise de soudure et le jeu d’assemblage. Un premier trajet à hauteur commune croisait les autres fils. Le trajet retenu change de hauteur avant de longer la carte. La cloison interne reçoit un passage de 1,36 × 8,15 mm, centré en Y = 5,61 et Z = −0,30 mm. Aucun perçage de la paroi extérieure.

Le contrôle Blender ne détecte aucune intersection de surfaces pour les six fils à 0,44 mm et les enveloppes élargies à 0,54 puis 0,64 mm. Les contacts simplifiés sont contrôlés au diamètre nominal. Cela ne démontre ni l’insertion, ni le jeu sous vibrations, ni l’étanchéité. Le rayon minimal de 0,746 mm doit être confronté à la fiche du fil retenu. Vérifier la rigidité du pont de matière près des passages de sondes. Prévoir une reprise d’effort indépendante des soudures et du pack. Contrôler le frottement sur la cloison et l’influence sur l’antenne avant essai porté.

## Ce que prédit le modèle électrique

[Premier calcul](bilan.txt) de 120 cas, puis [seconde série](front.txt) de 96 cas. Le verrou est remplacé par une sortie RUN imposée. L’essai évalue les tensions reçues, sans simuler la réaction logique à MR_N. PB et ARM sont contrôlés géométriquement. La résistance par conducteur varie de 30 mΩ à 2 Ω, l’inductance supposée vaut 60 nH et le couplage vers EN vaut 5 ou 50 pF. La variation de capacité des condensateurs est représentée par deux facteurs 0,55 et 1,15. Ces valeurs exploratoires ne proviennent pas d’une extraction du faisceau.

|État|Observation sur la seconde série|Conclusion de banc|
|---|---|---|
|0, montage nominal|EN atteint au plus 0,3034 V à l’arrêt et reste au-dessus de 1,662 V en marche.|Les seuils fonctionnels de 0,4 et 1,2 V sont respectés dans ce modèle. Mesurer aussi la pointe négative de −0,262 V.|
|1, fil EN ouvert|EN reste sous 0,256 V avec R41 et C41.|Le rappel local rend ce défaut détectable par une absence de démarrage.|
|2, retour de masse perdu|Le premier modèle impose un courant alors que la référence flotte. Il produit des tensions SYS négatives et devient physiquement incohérent.|Écarter ces valeurs. Modéliser les chemins de retour par les entrées et les protections avant de conclure sur IN1.|
|3, fuite de 1 kΩ entre USB et EN|À 115 µs, EN dépasse 2,19 V malgré la commande d’arrêt.|Risque de marche intempestive. Le rappel ne suffit pas en présence d’un pont conducteur.|
|4, fil MR_N ouvert|À 160 µs, la demande d’arrêt laisse MR_N proche de 4,4 V contre environ 12 mV avec le fil intact.|Perte de la commande distante. Contrôler IN9 en coupant le fil puis en simulant un blocage du logiciel.|

La première série utilise un interrupteur idéal et prédit jusqu’à 6,48 V de décalage de masse dans l’état 0. La seconde introduit une conductance progressive, deux capacités parasites, une charge résistive et un pas maximal de 25 ns. Le décalage tombe sous 0,56 V. Plusieurs paramètres ont changé ensemble. Les amplitudes ne sont donc pas qualifiées. Dans les deux séries, la transition imposée de 4,4 à 3,2 V en 1 µs peut faire tomber SYS local vers 2,91 V. Mesurer sa durée sous le seuil du superviseur avant de conclure à un arrêt.

## Reproduire

Rejouer [cable82](cable82.cir) et [front82](front82.cir) dans LTspice 26. Conserver les journaux puis lancer `bash verifier.sh` avec Blender 5, Python, KiCad 9 et pcbnew. Le script reconstruit la maquette et vérifie les faces, le masque, les centres des pastilles, les signaux et sept valeurs du schéma reprises dans les modèles. Les deux ERC et les deux DRC avec parité sont exigés sans violation.

Hors tension, mesurer les six continuités et les isolements adjacents. Sur alimentation limitée, relever les deux masses, SYS local, MR_N et EN pendant les transitions. Refaire le contrôle après traction et vibrations puis reprendre les essais ESD du [lot 02](../02-esd/README.md) sur le montage final. Garder les risques ouverts en attendant ces mesures.
