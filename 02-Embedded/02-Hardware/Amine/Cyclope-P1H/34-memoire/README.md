# H34 · Mémoriser le premier état valide de PG

**Décision F7.** Conserver le principe pour comparaison. Écarter cette réalisation de la définition produit. Un défaut de 10 ms après établissement du rail interrompt maintenant la marche pendant le masquage de KILL. Le dispositif reste aveugle au début de la montée et ajoute six poses. Il ne garantit pas la protection de la caméra avant la disparition du 3,3 V.

[Schéma](Verrou.pdf) · [Résultats](bilan.txt) · [Projection monocarte](projection.csv) · [AMDEC](AMDEC.csv) · [Témoin RC](../33-defaut/README.md)

## 1. Fonctionnement

U341 reprend le [SN74HCS00-Q1](https://www.ti.com/lit/ds/symlink/sn74hcs00-q1.pdf) de H27. La première porte abaisse SN quand PILOTE et PG_KILL sont hauts. Les portes 2 et 3 mémorisent la validation sur VU jusqu’à disparition de DEM. La quatrième inverse INH pour alimenter R342 et R11 sans charger la sortie PILOTE du pont EN. Les deux résistances de 160 kΩ en série demandent au plus 15,16 µA sous 4,8 V à −1 %, hors transitoires. La fiche donne une fuite d’entrée maximale de 1 µA aux rails sous 6 V. La grille d’essai ajoute les 225 nA de H27 à cette valeur. Les limites à tension intermédiaire restent à confirmer.

Une fois VU haut, Q331 conduit dès que PG retombe suffisamment. Il tire CLR_MEM bas via le drain ouvert PG, efface MEM et désactive PILOTE. R332 limite le courant issu de SAFE. Le prochain démarrage exige un nouveau front DEM dans ce modèle. En l’absence totale de PG, la chaîne dépend toujours de la temporisation de KILL du [TPS3424](https://www.ti.com/lit/ds/symlink/tps3424.pdf). Ne pas autoriser la caméra sur la seule foi de DEM.

## 2. LTspice 26.2.1, 351 exécutions

Les modèles de [H33](../33-defaut/README.md) sont complétés par trois portes comportementales à seuil unique, 15 ns de délai et 5 ns de transition. La quatrième est représentée par une copie idéale de PILOTE. Le nœud de commande DEM est extrapolé à 80 % de SYS. Pas de modèle constructeur validé pour l’ensemble, de véritable hystérésis, de métastabilité, de régulateur en boucle fermée, de clamp KILL ou de sonde réelle. Les comparaisons portent sur des hypothèses corrélées. Une surtension simulée contre la limite SYS + 0,3 V appelle une vérification matérielle.

- [81 démarrages isolés](fenetre.csv) et [72 usages](defaut.csv). R341 de 1, 10 ou 39 kΩ. Le couplage grille-source fait monter PG_KILL au-dessus de SYS. Maxima sur le banc isolé de 705, 442 et 148 mV. Lorsque PG manque, le banc isolé conserve la marche puisqu’il omet la voie de temporisation KILL.
- [108 défauts rapides](stress.csv). PG est rappelé pendant 100 µs, 500 µs ou 3 ms puis forcé bas durant 100 µs. Chaque ligne du tableau regroupe douze essais par délai, avec trois profils SYS, deux capacités 15 et 220 pF et deux fuites ±1,225 µA. Détection si MEM bas à 26 ms. Les 18 échecs initiaux de Newton convergent par Gmin. Les journaux sont conservés.

|R341|100 µs|500 µs|3 ms|Cas dépassant SYS + 0,3 V|
|---|---:|---:|---:|---:|
|39 kΩ|1/12|12/12|12/12|9/36|
|160 kΩ|4/12|12/12|12/12|0/36|
|1,6 MΩ|7/12|12/12|12/12|0/36|

Le retard de grille change aussi la charge apparente de PG. Le couplage capacitif peut maintenir la grille haute au début de la chute. Aucun de ces taux ne constitue une probabilité terrain. À 1,6 MΩ une fuite de 100 nA déplace la tension de 160 mV, contre 16 mV à 160 kΩ. Le schéma d’essai utilise 160 kΩ.

### Contre-essai de la variante à 160 kΩ

[90 usages](retenu.csv) croisant trois fuites et trois profils pour chaque scène. La colonne early observe EN 120 ms après le premier seuil prévu, tard à 650 ms, late 120 ms après le seuil de la deuxième pression théorique. Les deux injections de 10 ms commencent 100 ms après le seuil correspondant.

|Scène|Résultat sur les neuf combinaisons|
|---|---|
|0, menu|Marche maintenue|
|1 et 2, arrêt forcé et logiciel|EN et MEM bas en fin d’essai|
|3, perte au premier appui|EN bas à 120 et 650 ms. La seconde pression longue volontaire redémarre la carte puis force l’arrêt|
|4 à 6, touche coincée au démarrage, USB seul, appui bref|Aucun démarrage observé|
|7, perte durant le second appui|EN bas au contrôle late et en fin d’essai|
|8, PG toujours absent|EN encore haut à 120 ms puis bas à 650 ms. MEM reste haut en fin d’essai|
|9, PG absent durant 70 ms|Marche maintenue, aucune sanction du démarrage lent|

**Conséquence système.** La scène 8 empêche de créditer un effacement systématique. Tester un nouvel appui, le rebond de DEM et la réapparition de SYS après ce défaut. Pour la caméra, comparer la date de mise en sécurité des entrées au passage du 3,3 V sous son minimum. La coupure de EN ne résout pas les injections de [H16](../16-dvp/README.md). Le logiciel doit garder les demandes de rails inactives tant que le démarrage reste incertain, avec inhibition matérielle indépendante pour carte vierge.

## 3. Encombrement et reproduction

La projection H32 T3 passe de 118 à 124 poses pour Ac et B, respectivement 50 et 53 codes. R11 change de valeur. U341, C341, R342, R341, R332 et Q331 reprennent des codes existants. La disponibilité limitée de U341 relevée en H27 reste défavorable. Aucune nouvelle commande ni actualisation de stock. La boîte englobante du placement partiel atteint 263,44 mm². Ce chiffre ne mesure pas la surface additionnelle exploitable. Aucune allocation mécanique définitive.

Exécuter python3 generation.py puis les quatre fichiers .cir avec LTspice -b. Normaliser les fins de ligne et chemins des journaux, puis python3 controle.py pour les CSV et la synthèse. Dans bilan.txt, les neuf premières lignes donnent les intégrales en ms puis les extrema. Le groupe suivant reprend initial, early, run, late, post, memend par coin. Les lignes stress donnent option, délai indexé, effectif, détections, dépassements et extrema. Les lignes 160k comptent les niveaux hauts par scène dans l’ordre idle, initial, early, tard, run, late, post, memend puis donnent les extrema en volts.

Lancer python3 kicad.py, python3 schema.py puis python3 placement.py sous KiCad 9.0.8. Contrôle de 102 broches, ERC nul, zéro écart de parité et zéro violation géométrique à 0,15 et 0,20 mm. La maquette quatre couches comporte 24 poses, 18 passifs dans les formats autorisés et 68 connexions à réaliser (DRC 5). Aucune validation de routage, d’implantation complète, thermique, RF, JLCPCB ou d’immunité IEC. Ne pas fabriquer.
