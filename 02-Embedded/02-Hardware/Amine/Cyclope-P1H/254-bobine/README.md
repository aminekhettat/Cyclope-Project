# H254 · Courant de démarrage de L1 et des pistes LX1 et LX2

[Résultats jusqu’au premier échelon de charge](../250-temoin-u3/README.md). La crête de L1 reste à 2,506 A sur la fenêtre étendue à 650 µs.

**La crête H07 de 2,015 A ne couvre pas ce démarrage.** La [première fenêtre](Trace-300-360.csv) puis la [seconde](Trace-360-390.csv) portent la crête à 2,506 A à 363,139 µs. À 390 µs, la sortie atteint 2,844 V et PG reste bas. Le maximum est provisoire. Le [témoin Direct](../250-temoin-u3/README.md) omet les inductances locales des banques de condensateurs. Voir aussi la [chute de SYS](../255-source/README.md).

## Résultats provisoires

| Fenêtre en µs | Moyenne A | Efficace A | Crête A |
|---|---:|---:|---:|
| 300–360 | 1,069 | 1,240 | 2,440 |
| 307–310 | 0,341 | 0,525 | 1,207 |
| 310–320 | 0,809 | 0,848 | 1,379 |
| 320–340 | 1,105 | 1,156 | 1,927 |
| 340–360 | 1,648 | 1,696 | 2,440 |
| 360–390 | 1,469 | 1,529 | 2,506 |
| 300–390 | 1,203 | 1,343 | 2,506 |
| 390–400 | 1,164 | 1,191 | 1,642 |
| 300–400 | 1,199 | 1,329 | 2,506 |
| 400–410 | 1,234 | 1,282 | 1,837 |
| 300–410 | 1,202 | 1,325 | 2,506 |

Sur 300 à 390 µs, les 45 dépassements de la référence H07 cumulent 8,102 µs. Le plus long atteint 369 ns. La chute crête des pistes LX atteint 12,37 mV et leurs pertes cumulées 0,802 µJ contre 6,497 µJ dans la résistance de L1.

[Durées calculées](Durees.csv). Sur 300 à 360 µs, 29 passages au-dessus de 2,0154385 A totalisent 3,953 µs. Le plus long atteint 280 ns. Trois intervalles au-dessus de 2,4 A totalisent environ 49 ns. Le pas maximal sur la fenêtre atteint 25 ns et les données LTspice sont compressées. Les durées les plus courtes demandent un contrôle à pas fin sans compression. Le taux de présence de 6,59 % au-dessus de l’ancien pic se rapporte seulement à la fenêtre et ne donne pas une cadence de redémarrage du produit.

[Pertes calculées](Pertes.csv). Avec les deux résistances LX à 70 °C issues de [H232](../232-courant/Synthese.csv), la chute résistive cumulée à la crête vaut 12,05 mV. Entre 340 et 360 µs, les pistes dissipent ensemble 14,20 mW en moyenne, soit 0,284 µJ. La bobine à 40 mΩ dissipe 115,07 mW par effet Joule sur cet intervalle. Avec une résistance hypothétique portée à 47,86 mΩ à courant identique, la perte serait de 137,68 mW. La dernière valeur est une sensibilité, le calcul LTspice utilise 40 mΩ pour la bobine et 4,937 mΩ de cuivre. Le tableau distingue le total LX et ses deux contributions. Ne pas les sommer deux fois.

## Critères à vérifier

La [fiche Murata DFE201610P](https://www.murata.com/~/media/webrenewal/products/inductor/chip/tokoproducts/wirewoundmetalalloychiptype/m_dfe201610p.ashx#page=1) donne pour DFE201610P-R47M=P2 une inductance de 0,47 µH ±20 %, 40 mΩ maximum, 4,0 A au critère de diminution d’inductance de 30 % et 3,1 A au critère d’élévation thermique de 40 °C. Ces deux critères en courant continu ne sont pas interchangeables. Les colonnes d’écart de [Courants.csv](Courants.csv) sont de simples différences arithmétiques. Le calcul à inductance fixe ne permet pas de qualifier la saturation, les pertes magnétiques, la température interne ou l’échauffement peau et batterie.

Le contrôle exploratoire à 120 % de la crête requiert déjà 2,93 A. Refaire le bilan à la fin de la montée et pendant la charge, puis avec la courbe L(I,T), les tolérances, la température de la bobine et les répétitions de démarrage. Ne pas modifier le composant sur la seule base de ce témoin.

## Méthode

Depuis ce dossier, sous jetable.py à priorité basse, utiliser python3 cpu.py trace python3 relever.py suivi du chemin de Direct.raw pendant le calcul. Le script vérifie le circuit et archive uniquement des fenêtres closes avec les deux échantillons encadrant chaque frontière. Une nouvelle lecture contrôle les échantillons déjà conservés. Ensuite python3 cpu.py courant python3 integrer.py reproduit les tableaux hors ligne.

Sur chaque intervalle de durée dt avec courants a et b, l’intégrale du carré de l’interpolant vaut dt × (a² + ab + b²) / 3. Le script vérifie aussi la formule équivalente à partir du trapèze sur les carrés corrigé de dt × (b − a)² / 6. Les franchissements des seuils positifs et négatifs sont interpolés à chaque pas. La crête de 340 à 360 µs recoupe la [lecture indépendante de la rampe](../248-commutation/Direct-rampe.csv).
