# H29 · Retour de courant par le bus vidéo OV3660

**Décision.** Garder le raccordement direct comme témoin. Trois TXU0104 réduisent le pic simulé, mais les quatre commandes restent un chemin de retour. Ne pas ajouter les neuf pièces à la variante privilégiée de [H28](../28-budget/README.md). En priorité, vérifier une extinction matérielle commune qui décharge DOVDD avant la chute du 3,3 V et empêche les commandes d’alimenter l’ESP. La panne qui maintient DOVDD présent exige une protection indépendante ou la preuve de son exclusion. Aucune de ces sécurités n’est acquise.

[Schéma exploratoire](DVP.pdf) · [Calculs](bilan.txt) · [Brochage](brochage.csv) · [AMDEC](AMDEC.csv) · [Comparaison directe H16](../16-dvp/README.md)

## 1. Le défaut dépend du temps d’observation

On retire la source ESP à 3 ms, puis on force la décharge des 44 µF par une charge de 5 Ω plafonnée à 200 mA jusqu’à 6 ms. Les résultats suivants supposent un défaut maintenant la caméra alimentée par une source 2,8 V indépendante. Résistance résiduelle 100 kΩ, rappels 2,2 kΩ, fuite des traducteurs nulle pour séparer les chemins. La caméra commande onze niveaux hauts. Les diodes fictives ont un seuil de 0,3 V et une résistance de 50 Ω sur les commandes, 100 Ω au total par ligne DVP.

|Cas|Chemin supposé|V33 à 8,99 ms|V33 à 205 ms|
|---|---|---:|---:|
|0|Direct|2,499 V|2,500 V|
|1|Onze sorties isolées, commandes directes|0,306 V|2,479 V|
|2|Onze sorties et quatre commandes isolées idéalement|0 V|0 V|
|3|Une voie DVP en défaut passant|1,437 V|2,498 V|
|4|Quatre voies en défaut passant|2,374 V|2,499 V|
|5|Onze sorties isolées et RESETB tenu bas|0,231 V|2,453 V|

[Essai court](perteH29.csv) et [prolongé](longH29.csv). Avec 150 Ω de décharge, le cas 1 laisse encore 0,529 V à 205 ms. Avec 100 kΩ et une injection imposée de 2,5 µA par sortie isolée, le cas 2 atteint 0,122 V à 205 ms. Ces sensibilités ne prédisent ni le comportement des clamps réels ni une tension d’équilibre. Même un faible courant recharge progressivement un condensateur. Une lecture à 9 ms ne suffit pas à valider l’arrêt.

## 2. Coupure simultanée des deux sources

[Réserves de charge](communH29.csv) et [mesure du courant cumulé](picH29.csv). Les deux sources disparaissent ensemble. L’étage est simplifié en interrupteur idéal avec résistance passante de 0,2 Ω, sans chemin inverse dans le LDO. Charge caméra résistive équivalant à 0, 2 ou 30 mA sous 2,8 V. Décharge de 150 Ω ou 100 kΩ sur chacun des rails. Le tableau donne les maxima indépendants sur ces six combinaisons par capacité et architecture. Intégration de 3 à 16 ms.

|Capacité DOVDD|Direct, pic et charge|Onze voies isolées, pic et charge|
|---|---:|---:|
|2,2 µF|9,48 mA et 5,44 µC|2,96 mA et 5,31 µC|
|10 µF|36,82 mA et 24,92 µC|3,87 mA et 20,23 µC|
|47 µF|94,61 mA et 114,47 µC|4,27 mA et 38,42 µC|

L’isolement ralentit le transfert par les commandes restantes. Pour 10 µF, sans charge caméra et sous 100 kΩ, après 6,01 ms le maximum V33 est de 0,271 V avec les onze voies isolées et 0,0002 V en direct. Le pic direct s’est déjà produit pendant la décharge. Vérifier séparément la pointe, l’intégrale et le rebond tardif. Aucun seuil d’injection admissible n’est déduit. Les sorties caméra sont supposées actives même en sous-tension, et leur résistance réelle reste inconnue.

## 3. Candidat et incohérence fabricant

[TI TXU0104 SCES937B](https://www.ti.com/lit/ds/symlink/txu0104.pdf), figure 4-3, tableau 4-1 et sections 5.5 et 7.3. Les broches 7 à 12 du RUT sont B4Y, B3Y, B2Y, B1Y, VCCB et OE. Dans [SCEM786](https://www.ti.com/lit/zip/scem786), fichier TXU0104.ibs, le composant RUT utilise OE, B4Y, B3Y, B2Y, B1Y et VCCB. Le contrôle automatisé retrouve les six écarts et compare les 36 broches de la netlist au tableau. **Aucune association automatique de ce modèle.** Demander confirmation avant fabrication. Le sélecteur d’entrée IBIS ne fournit pas de point nominal 2,8 V. Aucun modèle PSpice compatible identifié sur la [fiche produit](https://www.ti.com/product/TXU0104).

- Port A sous DOVDD, port B sous V33. TI indique la haute impédance si un rail passe sous 100 mV ou est déconnecté dans les conditions spécifiées. Ioff à un rail nul atteint ±2,5 µA par borne sur la plage complète. Cette limite ne couvre pas toute la rampe et ne garantit pas le sens des fuites. Les calculs imposent une isolation instantanée idéale ou une fuite orientée vers l’ESP.
- Sortie sous charge statique de 0,1 mA, VOH ≥ V33 − 0,1 V et VOL ≤ 0,1 V. À rail commun de 3,135 V minimum, les marges statiques haut et bas calculées sont de 684 mV avant bruit et chute locale. Les niveaux de sortie OV3660 et les seuils du traducteur à 2,8 V restent à garantir. Les données 2,3 et 3 V ne justifient aucune interpolation contractuelle.
- OE actif haut sur EN_D évite une broche supplémentaire. Cette proposition active aussi les traducteurs avant stabilité du cœur. Garder LCD_CAM inhibé jusqu’à séquence H16 complète. Arrêter la capture avant l’horloge et la coupure du cœur. Mesurer OE et les onze sorties pendant défaut et démarrage vierge. Le banc de perte ne modélise pas ce délai de commande.

## 4. Nappe et synchronisation

[36 transitoires simultanés](dvpH29.csv), 396 lignes de résultats. Mêmes longueurs de cuivre P1E et nappe équivalente 21 ou 78 mm que H16. Charge à l’entrée 6, 15 ou 5 pF et à la sortie 10, 25 ou 8 pF. Seuils de Schmitt hypothétiques 0,60 et 1,96 V, sortie 3,3 V à travers 50 Ω. Entrées ESP à 25 et 75 % du rail. Le profil de ligne inclut les réflexions en amont uniquement. Le modèle simplifie les sorties en RC et ne couvre ni le bruit commun ni la diaphonie.

|PCLK|Fenêtre minimale avant / après en ns|Réserve la plus faible après 6 ns de décalage|
|---|---:|---:|
|12 MHz|39,54 / 40,06|33,54 ns|
|24 MHz|18,71 / 19,22|12,71 ns|
|48 MHz|8,29 / 8,81|2,29 ns|
|54 MHz|7,14 / 7,65|1,14 ns|

Les fronts source sont idéalement espacés d’une demi-période. Le délai identique sur toutes les voies est omis. Les essais retranchent 3, 6 ou 10 ns de désalignement global hypothétique. À 10 ns, les 90 évaluations par fréquence échouent à 48 et 54 MHz. Inclure dispersion entre boîtiers, gigue, déphasage du module, setup et hold de LCD_CAM. Le skew interne publié ailleurs dans la gamme ne constitue pas une garantie entre trois circuits. Viser 24 MHz PCLK pour la première mesure sur mire si le débit le permet. MCLK reste distinct.

## 5. Coût, intégration et vérification

[Catalogue JLCPCB](catalogue.csv) et [positions](occupation.csv). Trois [C5187176](https://jlcpcb.com/partdetail/C5187176) et six C1525 de 100 nF en 0402 ajoutent 0,93 à 1,88 USD, 35,13 mm² de rectangles et un nouveau code à H28 Ac mixte, soit **51 codes pour 119 pièces**. Le volume de stock observé était de 5 072 traducteurs. Aucun coût de pose. La version PW est plus grande et plus chère. Un SN74AVC16T245DGVR à 1,51–2,67 USD est une piste de comparaison volumineuse à 48 broches. Deux SN74AXC8T245RJWR coûtent ensemble 20,64–26,26 USD sur ce relevé et la [table des seuils TI](https://www.ti.com/lit/ds/symlink/sn74axc8t245.pdf) laisse un intervalle entre 2,7 et 3 V. Ces deux références restent au stade documentaire.

À V33 = 3,3 V, une charge externe de 10 pF par voie et onze voies commutant chacune à 24 millions de montées par seconde demanderaient 8,71 mA sur les sorties, par la relation I = C × V × f. Il s’agit d’un stress capacitif, une partie de cette charge existe déjà en direct. Mesurer le différentiel de consommation interne et externe sur images réelles et la veille sur chaque rail avant toute conclusion sur l’autonomie.

KiCad 9, sous-ensemble sans piste sur le contour d’étude 42 × 19 mm, quatre couches. Empreinte RUT0012A d’après TI, plages 0,70 × 0,20 mm au pas de 0,40 mm. U293 porte les synchronisations, A4 à la masse et B4Y libre. [ERC](erc.rpt) zéro, [DRC](drc.rpt) et [essai 0,20 mm](drc-020.rpt) sans écart géométrique ou de parité. Il reste 21 connexions physiques internes en attente. J0 virtuel ne teste pas le routage des onze entrées et sorties. Placement local, modèle 3D, dégagements de la monocarte complète et assemblabilité JLCPCB restent à vérifier.

## Reproduction

1. Depuis H29, exécuter python3 banc.py avec H16 présent. Lancer LTspice 26.2.1 en mode -b sur les cinq fichiers .cir depuis un répertoire de calcul. Copier les .log en normalisant les chemins. Exécuter python3 controle.py répertoire_de_calcul avec NumPy et le RAW de dvpH29. Les 396 exécutions incluent 108 répétitions instrumentées. La sonde de courant ne doit pas déplacer le maximum tardif de plus de 1 mV. Tolérance numérique de 10 fC sur l’intégrale nulle.
2. Exécuter python3 kicad.py, python3 schema.py et python3 placement.py avec pcbnew. Lancer python3 brochage.py chemin_vers_scem786.zip. Le script contrôle la somme de l’archive TI avant lecture. Aucune pièce constructeur importée automatiquement.
3. Vérifier sur banc V33, DOVDD, RESETB, PWDN, SCL, SDA et les onze voies. Reproduire perte locale et commune, source USB branchée ou absente, veille et capture. Relever courants par chemin, extinction et absence de redémarrage jusqu’à stabilisation. Aucun essai physique réalisé.
