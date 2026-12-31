# H01 · Faisabilité avant schéma

**Décision en attente.** Le volume nominal accepte les gabarits de base. La faisabilité de la monocarte complète reste ouverte. Aucune nouvelle piste ni modification du schéma. Les [27 obligations P1F](../../Cyclope-P1F/Documents-R3/09-Allocation.csv), l’[AMDEC initiale](../../Cyclope-P1F/Documents-R3/03-AMDEC.csv) et les [cinq scénarios ESD](../../Cyclope-P1G/02-esd/AMDEC-ESD.csv) alimentent la [revue par fonction](allocations.csv). Réexaminer les modes P1G transférables, en particulier la commande et la thermique. Aucune clôture par changement d’architecture.

## Géométrie mesurée

Les [deux sources](sources.txt) du 30 décembre sont lues en arrière-plan avec Blender 5.0.1, scripts embarqués désactivés. Chaque empreinte SHA-256 est identique avant et après lecture. Les [volumes P1](Cyclope-P1.csv) et la [coupe RFQ](Integration.csv) sont des boîtes englobantes en millimètres. Les [distances](jeux.csv) ne comprennent ni tolérance ni déformation. Le repère utilise X pour la longueur, Z pour la hauteur et Y pour l’épaisseur.

- Enveloppe mesurée 100 × 29 × 16 mm hors pince. Carte de 42 × 19 × 1 mm, X de 9 à 51 et Z de −12 à 7. Le contour KiCad P1E dépasse ce rectangle de 18 × 1,5 mm au fond. Les centres des 105 empreintes confirment la transformation X = x − 70, Z = 70 − y. La languette arrive à Z = −13,5 mm, au contact du fond. Replacer les composants à l’intérieur du rectangle avant de dessiner les retenues.
- LP112442 de la coupe RFQ, candidat nominal 1 250 mAh à confirmer. Jeux de 3 mm à chaque extrémité, 1,5 mm en hauteur par côté, 0,5 mm à la CTN et 0,58 mm au fil TS. Vérifier pack protégé complet avec tolérances et gonflement. J3 absent du gabarit et position P1E éloignée du pack. Évaluer les équivalents JLCPCB avant toute autre source.
- J1 touche le flanc et sa face est en retrait de 0,5 mm. La prise, l’embout moulé et le joint demandent une vérification d’insertion. Le dessus de l’antenne a 0,25 mm de jeu mécanique. Son dégagement radio reste à démontrer. La scène ne représente qu’une touche et aucune fixation qualifiée.
- Support optique à 0,5 mm du cadre et verre en retrait de 0,92 mm. Contacts de nappe et J2 se recouvrent de 0,05 mm suivant Y dans ces volumes. Vérifier la zone réelle de contact et le verrou FPC. Reprendre le maintien, la sortie LED et l’accès aux trois commandes sans changer l’enveloppe. Les volumes thermiques ne prouvent aucune température de peau ou de cellule.

## Liste réduite à instruire

La [liste par code](base.csv) reprend exactement les [repères documentés en P1F R3](../../Cyclope-P1F/Documents-R3/05-Composants.csv). Même unité de compte pour les deux produits, soit toutes les pièces disposant d’un code catalogue, sans pastilles de test, mécanique, pack, faisceau ni module optique externe. P1E compte 34 codes et 84 pièces, contre 66 et 208 dans le [témoin P1G](../../Cyclope-P1G/90-fronts/ensemble.csv). Le retour à cette base représente 32 codes et 124 pièces d’écart. Cette différence ne constitue pas un gain validé. La base ne couvre pas toutes les sécurités demandées. Les prix historiques P1 sont rapprochés par code, ND signifie absence de prix comparable. Le quota historique AXP2101 est nul. Recontrôler le stock et le profil usine avant engagement.

Garder en étude AXP2101 C3036461 pour charge, chemin système et jauge, TPS63802 C2845237 depuis VSYS, ESP32-S3 C2913202 et TPS259474 C2864845. Comparer à la solution BQ24074 + MAX17048 et aux alternatives intégrées sur le même périmètre. Interdire toute dépendance au logiciel pour établir la première alimentation. Ne pas relier directement le réveil du PMIC à l’autorisation du convertisseur. Vérifier la mémoire matérielle à relâchement, les inhibitions thermique et défaut, le superviseur, la protection des rails caméra et les niveaux logiques avant de figer les références supplémentaires. Chiffrer par repère encombrement, coût, courant, autonomie, risques et disponibilité. Aucun retrait de protection n’est acquis.

## Essais initiaux

Sur copie de P1E, [ERC](erc.rpt) avec dix broches U1 non raccordées à instruire, [DRC et parité](drc.rpt) sans écart, [formats et couches](contraintes.txt) conformes. Les résultats s’appliquent au témoin.

Le [banc LTspice](busH01.cir) examine le rappel direct 2,2 kΩ ±1 % vers V33 avec drain ouvert équivalent de 100 ou 300 Ω. Les [60 cas](busH01.csv) donnent 55 à 753 ns de montée entre 30 et 70 %. 24 dépassent la cible de comparaison de 300 ns. Le niveau bas atteint 0,436 V et le courant 1,58 mA dans les pires cas respectifs. Le [contrôle analytique](bilan.py) vérifie le diviseur et le temps RC. La tension admissible des entrées AXP, les seuils, le courant absorbable et l’injection hors tension restent inconnus pour le lot. Garder la liaison directe conditionnelle.

Rejouer depuis ce dossier avec `bash mesurer.sh >sources.txt`, puis `python3 audit.py`. Les fichiers Blender sont recherchés sous `~/Documents/Codex-Tour`. Rejouer busH01.cir en mode batch sous LTspice puis `python3 bilan.py >bilan.txt`.
