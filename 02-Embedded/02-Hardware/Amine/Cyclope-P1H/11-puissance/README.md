# H11 · Étage de charge BQ25628, variante B

**Décision provisoire.** Étudier 1 µH, 4,7 kΩ sur ILIM et 22 µF sur SYS pour une entrée déjà protégée et identifiée à 1,5 A ou 3 A. Cette branche d’étude laisse ouverte la charge sur PC. Ne jamais admettre un port USB par défaut sur la seule foi de cette résistance. La variante reste bloquée pour intégration produit sur le verrouillage de CE, les fenêtres thermiques H09 et la validité des capacités sous tension.

[Schéma](Charge.pdf) · [Nomenclature du bloc](nomenclature.csv) · [Sous-total B](cumul.csv) · [Contrôles LTspice](bilan.txt) · [Distances](distances.csv) · [AMDEC](AMDEC.csv)

## Choix de composants

Les règles viennent des §7.3, 8.3.3.4, 9.2 et 11 du [BQ25628, révision C](https://www.ti.com/lit/ds/symlink/bq25628.pdf). Voir le [relevé JLCPCB](catalogue.csv) et les [références partagées](../02-axp/catalogue.csv). Les quantités sont un instantané de consultation du 31 décembre, sans réservation.

|Repère|Fonction et justification|Point à vérifier|
|---|---|---|
|U91|BQ25628RYKR C6055599, power path et charge à découpage sur SYS. Voir [empreinte H10](../10-empreinte/README.md).|Aucune jauge SOC intégrée. Ajouter MAX17048 et son découplage au bilan final.|
|L91|[1 µH C882953](https://www.lcsc.com/product-detail/C882953.html), 0806, 70 mΩ, saturation annoncée 3,1 A. 3 254 unités relevées contre 4 pour 1,5 µH C882957 à 110 mΩ de même taille.|Relever inductance résiduelle en courant et en température. À −20 %, 0,80 µH laisse 0,12 µH avant la borne basse TI.|
|C91, C92|47 nF 16 V entre BTST et SW, 4,7 µF 10 V entre REGN et masse. Valeurs dédiées demandées par TI.|Vérifier les courbes de polarisation. Ne pas mutualiser avec un autre rail.|
|C93, C96|1 µF VBUS et 10 µF BAT. La table 7.3 prime sur les conditions de courbes à 1 µF BAT.|Inclure C93 et la charge du nœud PMID dans l’appel de courant réel.|
|C94, C97|10 µF de réserve et 100 nF au plus près de PMID. Ce dernier partage le code C1525 du verrou.|Le chemin de retour sur la même face conditionne le bénéfice.|
|C95|22 µF au lieu de deux 10 µF. Un placement économisé, même référence que les sorties H07. Surcoût indicatif de 0,0038 à 0,0065 USD à bornes de prix correspondantes.|Pour 10 µF effectifs il faut conserver au moins 45,5 % du nominal. À 30 % il reste 6,6 µF. Qualifier la pièce ou réviser le montage.|
|R91|4,7 kΩ 1 % sur ILIM. Moins de courant accessible qu’avec 2 kΩ pour un même résultat sur la grille de charge seule.|KILIM publié à 1,6 A. Toute extrapolation requiert mesure avant validation.|
|R92, R93|5,23 kΩ et 30,1 kΩ pour CTN 103AT. Référence TI non modifiée pour séparer les risques de H09.|Coupure thermique distincte obligatoire. TS_BIAS est intermittent.|
|R94|10 kΩ de SYS à CE_N pour interdire la charge sans autorisation externe à drain ouvert.|Environ 352 µA dans le rappel à 3,52 V en charge. La montée de SYS ne garantit pas l’inhibition initiale.|
|R95, R96|10 kΩ vers REGN pour PMID_GD selon TI et 10 kΩ vers V33 commuté pour CHG_INT_N. STAT libre, QON avec rappel interne.|Vérifier les fuites hors tension, le coût d’un état bas et l’absence de retour via SCL et SDA.|

## 642 cas LTspice avant intégration

**Dimensionnement de L91.** Les 54 cas [PWM](buckH11.csv) utilisent des nœuds idéaux à tensions imposées et trois couples fréquence et inductance. Pour D = VSYS / VIN, l’ondulation crête à crête vaut VSYS × (1 − D) / (f × L). Le cas 5,25 V vers 3,52 V à 1,35 MHz et 0,8 µH donne 1,074 A d’ondulation pour une charge de 320 mA. Le maximum de courant atteint 0,857 A et les pertes cuivre estimées 13,9 mW. À 1,5 µH les maxima sont de 0,678 A et 16,0 mW. Les tensions crête à crête de SYS atteignent respectivement 23,7 et 15,8 mV avec 22 µF nominaux. Ces calculs n’incluent ni saturation, ni pertes magnétiques, ni la consommation simultanée du produit.

La conduction continue imposée donne six creux négatifs sur 18 pour 1 µH. Les 24 cas [à courant discontinu ou continu selon la charge](discontinuH11.csv) recalculent la durée d’impulsion par conservation de la charge et imposent une phase à tension nulle aux bornes de L. À 320 mA, la pointe atteint alors 0,829 A avec 1 µH. Le mode PFM interne, les transitoires de contrôle, le court-circuit et la recharge d’une cellule réelle restent à mesurer.

**Découplage.** Les 54 essais [PMID](pmidH11.csv) imposent une impulsion rectangulaire de 860 mA, fronts de 2 à 10 ns, chemins parasites de 0,6 à 3 nH et réserve effective de 3 à 9 µF. Le découplage local modélisé par 75 nF et 0,4 nH réduit l’excursion dans les 27 paires. Le pire crête à crête passe de 4,80 à 0,55 V. Ces extrêmes dépendent du modèle sans écrêtage. Ils servent à départager les placements et ne prédisent aucune surtension réelle aux broches.

**Entrée.** Les 486 cas [source](sourceH11.csv) imposent 1,354 W utiles, dont 10 mW auxiliaires, plus 0,5 mA amont, rendement 80 ou 90 %, tension source de 4,75 à 5,25 V, chemin total de 0,15 à 0,75 Ω et VINDPM de 4,416 à 4,784 V. Le calcul du courant prend le minimum entre besoin, ILIM et marge de chute de tension. Il s’agit d’un modèle statique. La colonne cible indique seulement que la puissance demandée est disponible.

|RILIM|Plafond extrapolé hors auxiliaires|Cible atteinte / 162|Limité par tension|Limité par courant|
|---|---:|---:|---:|---:|
|4,7 kΩ|474 à 591 mA|132|30|0|
|6,19 kΩ|360 à 449 mA|127|30|5|
|2 kΩ|1 114 à 1 389 mA|132|30|0|

Aucune de ces valeurs ne prouve la conformité au courant autorisé par le port. Le filtre série 1,2 kΩ et 330 nF en parallèle sur RILIM est requis pour un réglage inférieur à 400 mA ou supérieur à 2 A avec 2,2 µH dans ce dernier cas. La variante à 6,19 kΩ frôle cette frontière. L’admission USB indépendante devra rester sûre si EN_EXTILIM est effacé, en suspension, sans firmware, batterie absente et après un défaut. L’état OTG doit rester interdit.

**Inhibition.** Les 24 cas [CE](ceH11.csv) imposent une rampe SYS, un drain de 100 Ω et 20 pF à 1 nF. À SYS = 1 V, seuil de diagnostic arbitraire, le haut de 0,78 V est atteint dans 9/12 cas pour 10 kΩ et 6/12 pour 100 kΩ. Après libération, à 4,9 fois la durée de rampe, le haut revient dans 12/12 et 11/12 cas. Aucun délai interne du chargeur n’est modélisé. La source en amont et le contrôleur de sécurité doivent empêcher une charge non autorisée avant stabilisation. Sur carte vierge, relever simultanément CE, VBUS, SYS, TS, IBAT et EN.

## Implantation et budget

KiCad 9.0.8, 54 broches connectées vérifiées, ERC zéro après déclaration des ports I²C bidirectionnels du maître. Quatre couches, 13 passifs de 0402 à 0806, 15 placements et 12 codes pour 2,4918 à 3,4657 USD. Rectangle de projection de 113,078 mm². Le DRC de placement ne détecte aucune collision ni erreur de parité. Il reste **27 liaisons manquantes** et le code de sortie est 5. J0 représente des interfaces virtuelles. Cette projection sur la monocarte ne valide ni les règles PCBA complètes, ni les dégagements de l’assemblage.

Les distances du centre de C97 aux contacts PMID et GND valent 1,40 mm environ par borne. L91 se trouve à 3,15 mm de SW et sa seconde borne à 5,20 mm du centre de SYS. Rapprocher L91 de C95 avant routage. TI recommande plusieurs vias pour SW et les retours de puissance. Réserver une masse interne continue et l’autre couche interne pour le trajet court de SW, loin des lignes I²C. Réduire les vias seulement après vérification de l’impédance et de l’échauffement. Aucun cuivre tracé.

Le sous-total **26 codes et 49 pièces pour 5,3172 à 8,0283 USD** réunit le convertisseur H07 option 1, le verrou H08 et le bloc H11. Il ne faut pas y ajouter à nouveau H05 ou H10. Hors assemblage, jauge, protection USB, coupures, sondes indépendantes, connectique, ESP, caméra et commandes. Toute comparaison des 49 pièces aux 84 de P1E serait prématurée.

Rejouer les cinq .cir en mode batch LTspice 26.2.1 et conserver les .log. Exécuter avec Python 3 les scripts controle.py, schema.py, placement.py puis cumul.py depuis ce dossier. Le contrôle numérique compare pointes et moyennes aux relations analytiques à 1 mA près et recalcule indépendamment les limites statiques. Les empreintes et volumes locaux reprennent H07 et H10. Le banc de puissance ne comprend aucun macromodèle fabricant du BQ25628. Aucune mesure sur matériel.
