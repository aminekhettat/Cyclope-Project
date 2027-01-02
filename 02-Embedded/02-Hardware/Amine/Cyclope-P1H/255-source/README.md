# H255 · Appel sur SYS au démarrage de U3

[Suite du témoin Direct](../250-temoin-u3/README.md). Le PG du modèle franchit 2 V à 440,835 µs. La fenêtre de 300 à 700 µs conserve le creux de SYS estimé à 3,183 V.

**Garder la caméra inhibée pendant la rampe de U3.** Dans le témoin Direct, SYS estimé passe sous 3,20 V dès 361,269 µs. Le minimum de 3,1831 V laisse un déficit de 16,9 mV. Les huit excursions totalisent 9,235 µs, dont 7,768 µs en continu. PG reste sous 0,72 mV à 400 µs. Ce cas se produit avant la demande de charge radio et avant toute autorisation caméra. Il ne justifie donc pas un défaut caméra mémorisé à chaque démarrage.

| Fenêtre en µs | Courant source efficace | Pic source | Minimum SYS estimé | Minimum VIN |
|---|---:|---:|---:|---:|
| 300–360 | 0,525 A | 1,241 A | 3,2083 V | 3,0723 V |
| 360–390 | 1,207 A | 1,521 A | 3,1831 V | 3,0231 V |
| 390–400 | 1,037 A | 1,118 A | 3,2194 V | 3,1040 V |
| 400–410 | 1,126 A | 1,232 A | 3,2091 V | 3,0827 V |

La [source](Source.csv) culmine à 366,160 µs avec 2,310 A dans L1. Au pic de L1 à 363,139 µs, elle fournit 1,456 A. Le courant de la branche U3 dépasse les 0,771 A du scénario H232 pendant 50,469 µs sur 300 à 400 µs. Intégrer ce cas séparément au bilan de démarrage. Le courant du pack reste à établir avec le modèle de U1 et ses réserves locales.

Sur les 90 premières µs, les 201,236 µJ fournis se répartissent entre 189,805 µJ transmis à VIN, 5,423 µJ dissipés en amont, 4,137 µJ à l’aller, 1,862 µJ au retour et 0,010 µJ stocké de plus dans les 20 nH. Le résidu absolu est inférieur à 0,12 nJ. À courant figé, la résistance amont maximale pour rester à 3,20 V serait de 78,88 mΩ au lieu de 90 mΩ. Toute modification réelle impose de recalculer la rampe.

**Critère de reprise.** Attendre PG stable puis contrôler SYS et les rails caméra selon [H239](../239-seuils/README.md). Une lecture unique avant la rampe peut manquer la chute. Vérifier simultanément SYS à U1.34, VIN à U3.10, V33 au WROOM et PG sur un démarrage complet. La tenue de U1 pendant cette excursion et la durée de qualification restent ouvertes.

## Comment lire les tensions

Le [témoin Direct](../250-temoin-u3/Direct.cir) place 3,32 V derrière une résistance et une inductance de 20 nH. Son courant amont est −I(Vsys). Le [cuivre J à 70 °C](../245-cem/Source.csv) représente 99,560 mΩ sur cette boucle, dont [68,660 mΩ à l’aller](../232-courant/Synthese.csv) et 30,900 mΩ au retour. Les 90 mΩ restants sont une hypothèse amont. Pour estimer SYS, on place ici les 20 nH en aval de ces 90 mΩ. On obtient SYS estimé = 3,32 V − 90 mΩ × I. Une partie de l’inductance en amont modifierait cette estimation de −L_amont × dI/dt. VIN est la tension locale simulée à U3. Le seuil de 3,20 V de [H239](../239-seuils/README.md) concerne SYS. La comparaison de VIN au même niveau sert à localiser la chute.

La [trace H254](../254-bobine/README.md) est compressée. Chaque tronçon comprend les deux échantillons encadrant ses bornes. Le script contrôle le condensat du circuit et les sept colonnes communes à deux tronçons successifs. Les [durées](Limites.csv) interpolent chaque franchissement. Une excursion qui traverse la frontière peut être comptée dans chaque tronçon. Lire la dernière ligne de chaque test pour le bilan global.

## Contrôle par conservation de l’énergie

Le [calcul](source.py) intègre V × I avec l’intégrale exacte du produit de deux interpolants linéaires sur chaque intervalle. Le [bilan](Energie.csv) compare l’énergie fournie à 3,32 V avec l’énergie reçue à VIN, les pertes dans les trois résistances et la variation de ½ L I² des 20 nH. Le contrôle échoue si le résidu dépasse 0,1 % de l’énergie fournie. Cela vérifie les signes et l’échelle du modèle. La répartition des pertes repose sur les matrices H232. La batterie et le comportement de l’AXP restent hors de ce calcul.

Rejouer dans ce dossier avec `python3 cpu.py bilan python3 source.py` après extraction H254. Les énergies en µJ et les charges en µC portent sur la fenêtre indiquée. Ne pas additionner le cumul et les tronçons.

## Après l’émission

Sur [700 à 790 µs](Source.csv), la source débite 216,91 mA en moyenne et 224,66 mA efficaces. Le minimum de SYS reconstruit vaut 3,27011 V. Sur la fenêtre cumulée de 300 à 790 µs, la [garde minimale](Limites.csv) reste de −16,91 mV face à 3,20 V. Les huit passages sous le seuil totalisent 9,235 µs. Cette comparaison sert au dimensionnement. Elle ne démontre ni une réinitialisation réelle ni un fonctionnement sûr du capteur. Vérifier SYS et l’entrée des LDO au démarrage avant de libérer la caméra.
