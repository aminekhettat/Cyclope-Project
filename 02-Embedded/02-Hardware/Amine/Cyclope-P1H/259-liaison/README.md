# H259 · Courant réel du modèle entre U3 et le port WROOM

**Réserve H271.** Le banc utilise une liaison U3 vers U4 de 176,04 mΩ en J. La [correction du trajet de masse](../271-banc/README.md) donne 114,76 mΩ. Conserver ces résultats comme témoins historiques.

## Front de charge simulé

Le [témoin Direct](../250-temoin-u3/Direct.cir) fait passer la charge du WROOM de 95 à 355 mA en 100 ns. La charge auxiliaire locale passe simultanément de 100 à 120 mA. Les 475 mA sont donc demandés en deux points. La liaison U3 vers le WROOM conduit seulement 93,46 mA à la fin de la rampe radio. Les condensateurs locaux prennent d’abord le relais. Ce résultat est simulé. Le calendrier du banc ne reproduit pas la temporisation de démarrage de [H257](../257-reset/README.md).

| Fenêtre en µs | Demande WROOM en nC | Liaison en nC | Décharge locale en nC | Courant efficace de liaison en mA |
|---|---:|---:|---:|---:|
| 600 à 600,1 | 22,500 | 9,115 | 13,393 | 91,15 |
| 600,1 à 601 | 319,500 | 168,756 | 150,741 | 193,06 |
| 601 à 603 | 710,000 | 658,015 | 51,983 | 329,93 |
| Ensemble | 1 052,000 | 835,885 | 216,117 | 289,87 |

La [banque locale](Charge.csv) fournit 59,5 % de la demande radio sur le front puis 20,5 % sur les trois premières microsecondes. Le [courant](Port.csv) culmine à 358,87 mA pendant la recharge partielle. L’aller de 97,760 mΩ dissipe 24,64 nJ et le retour de 78,281 mΩ dissipe 19,73 nJ sur ces 3 µs. Les ESR des quatre condensateurs dissipent ensemble 0,60 nJ. Le terme inductif de la liaison atteint 14,14 mV en valeur absolue. La tension du WROOM passe de 3,2731 à 3,2310 V sur cette fenêtre. L’échauffement en fonctionnement exige le cycle complet et sa répétition.

### Contrôles de conservation

Le [calcul de liaison](liaison.py) utilise les tensions des [traces](../254-bobine/Trace-600-603.csv) de Direct depuis 500 µs. La solution de L di/dt + Ri = Vout − Vradio prend la différence de tension affine sur chaque intervalle. La boucle de [H246](../246-v33/README.md) est celle du modèle, avec L = 49,977 nH et R = 176,040 mΩ. La décomposition aller et retour correspond à l’injection isolée, sans cumul de la colonne des chutes simultanées de H232.

En parallèle, le calcul résout les quatre branches RC depuis la tension WROOM seule. Il compare la charge perdue par ces capacités à la différence entre demande radio intégrée et courant de liaison intégré. Les [écarts de charge](Charge.csv) restent sous 0,033 % sur les sept fenêtres jusqu’à 603 µs. La somme instantanée des courants présente un résidu maximal de 0,957 mA. La dissipation RI² est recoupée avec le travail électrique diminué de la variation de ½LI², à moins de 0,003 pJ. La [subdivision des intervalles](Precision.csv) par quatre modifie le courant efficace de moins de 1,78 µA. Le premier essai de subdivision avait créé des dates identiques par arrondi. Le script conserve chaque date distincte et vérifie que tous les pas sont positifs.

## Impact des boucles locales et de C22

À [tension de sortie U3 imposée](transfert.py) par la trace Direct, le modèle résout les courants de huit condensateurs et leur tension interne avec les neuf inductances couplées de H246. La contrainte de courant au port WROOM fixe le courant de liaison. Le calcul inclut les limites avant et après rupture de pente. Le témoin sans inductances locales retrouve la tension WROOM enregistrée à moins de 11 µV. Pour les autres calculs, les capacités valent 50 % du nominal avec 20 mΩ et 0,5 nH par branche. Les matrices utilisent la géométrie H227 ou V1. La [comparaison](Rejeu.csv) utilise un pas maximal de 0,25 ns entre 600 et 603 µs et vérifie les extrema face au pas de 0,5 ns. Elle ne reconstitue pas le contenu haute fréquence perdu dans la trace source.

| Cas | Minimum radio entre 600 et 603 µs | Crête du courant de liaison |
|---|---:|---:|
| Direct, sans inductance locale | 3,230971 V | 358,88 mA |
| H227 | 3,221695 V | 354,69 mA |
| V1 | 3,221695 V | 354,69 mA |
| V1 avec C22 seul à 1 µF | 3,229250 V | 349,67 mA |
| V2, modifications sur la sortie | 3,229248 V | 349,72 mA |

Le calcul isole le réseau passif aval. Il ne rend pas à U3 la variation de charge, ne simule pas sa boucle de régulation et ne compare pas le découplage d’entrée. La validation active de [H256](../256-regulation/README.md) et la mesure physique restent nécessaires.

## Décision pour C22

**Garder 100 nF sur H227. Continuer l’essai séparé du 1 µF.** La [fiche Samsung CL05A105KA5NQNC](https://product.samsungsem.com/mlcc/CL05A105KA5NQN.do) identifie un X5R de 1 µF, 25 V, 0402. Les données de polarisation sont typiques. La [fiche de caractéristiques](https://datasheet.octopart.com/CL05A105KA5NQNC-Samsung-Electro-Mechanics-datasheet-181551176.pdf#page=1) indique une excitation de 1 kHz et 1 V efficace pour le balayage sous tension continue. Ces données ne garantissent pas une capacité minimale en service à 3,3 V sous faible ondulation. La tolérance nominale ne couvre pas à elle seule la polarisation, la température et le vieillissement. La valeur de 25 % reste une hypothèse de sensibilité.

Les [54 rejeux](Sensibilite.csv) croisent deux valeurs nominales, trois fractions effectives de C22 (25, 50 ou 100 %), trois ESR (5, 20 ou 50 mΩ) et trois ESL (0,25, 0,5 ou 1 nH). Seul C22 varie sur le placement V1. Chaque couple compare le minimum du 1 µF à celui du 100 nF, sans supposer que les deux minima sont simultanés.

| Fenêtre | Gain à paramètres appariés | Gain sur 729 combinaisons indépendantes | Couples favorables |
|---|---:|---:|---:|
| 555 à 599,9 µs | +0,141 à +0,587 mV | +0,105 à +0,618 mV | 729 |
| 600 à 600,1 µs | +12,152 à +20,743 mV | +8,006 à +23,286 mV | 729 |
| 600 à 603 µs | +4,303 à +10,131 mV | −0,466 à +14,282 mV | 720 |

Les [neuf inversions](Limites.csv) sont confirmées au pas maximal de 0,125 ns sur le front et sa suite jusqu’à 603 µs. Elles combinent 100 nF effectifs à 50 mΩ et 250 nF effectifs à 5 mΩ pour les neuf couples d’ESL. L’effet est tardif, entre 601 et 603 µs. Le [tableau complet](Gains.csv) distingue le gain initial du minimum sur 3 µs. Avec 500 nF puis 1 µF effectifs, le gain minimal sur 3 µs vaut respectivement 1,069 et 4,323 mV parmi les 243 couples de chaque groupe. Cette grille discrète ne constitue ni une probabilité ni un seuil garanti. Mesurer l’impédance complexe montée sous polarisation et vérifier le creux, le rebond, le relâchement et les pertes au palier établi avant décision.

### Reproduction

Dans ce répertoire sous jetable.py à priorité basse, utiliser `python3 cpu.py nom python3 script.py` pour chaque étape dans l’ordre liaison.py, transfert.py, sensibilite.py, comparer.py et coins.py. Les calculs de sensibilité utilisent un pas maximal de 0,5 ns sur les 3 µs après 600 µs. Les vérifications resserrent ce pas sur les points nominaux et les couples critiques. Les essais suivants doivent rester identifiés séparément de ce rejeu à tension imposée.

## Suite du palier de 603 à 625 µs

La [liaison](Port.csv) atteint 370,46 mA en crête et 357,97 mA efficaces. La tension simulée au WROOM reste entre 3,23083 et 3,24499 V. Sur 22 µs, la charge de 355 mA demande 7,810 µC et les condensateurs récupèrent 64,03 nC. La piste et son retour dissipent ensemble 0,4963 µJ. Le [recoupement](Charge.csv) des pertes donne un écart inférieur à 0,013 pJ sur ce tronçon. La fenêtre ne couvre pas encore la fin du palier.

## Plateau de 625 à 650 µs

Sur la [trace archivée](../254-bobine/Trace-625-650.csv), le WROOM reçoit 3,24176 à 3,24361 V. La [liaison](Port.csv) conduit en moyenne 354,814 mA, avec 354,868 mA efficaces et 365,985 mA crête. Les condensateurs locaux fournissent 4,62 nC sur 8,875 µC demandés. La perte résistive aller et retour atteint 0,5542 µJ en 25 µs, soit 22,17 mW pendant cette fenêtre. La charge totale de 475 mA est intégralement appliquée de 600,1 à 650 µs selon le [contrôle des paliers](../248-commutation/Direct-paliers.csv). La réponse à la suppression de cette charge reste à qualifier.

## Plateau de 650 à 700 µs

La [trace de 63 803 points intérieurs](../254-bobine/Trace-650-700.csv) conserve 475 mA au total. Le port WROOM varie de 3,24141 à 3,24315 V. La liaison conduit 354,95 mA efficaces. Sa perte aller et retour atteint 1,109 µJ sur 50 µs, soit 22,18 mW. Le [courant de L1](../254-bobine/Courants.csv) atteint 1,033 A et le minimum estimé de [SYS](../255-source/Source.csv) vaut 3,270 V. Cette fenêtre s’arrête avant la descente de charge à 700,1 µs.

## Descente de charge à 700,1 µs

Pendant les 100 ns de descente du courant radio de 355 à 95 mA, la [liaison](Port.csv) conduit encore 359,69 mA à la fin de la rampe. Les condensateurs locaux récupèrent [13,58 nC](Charge.csv) pendant cette rampe, puis 211,66 nC au cours des 4,8 µs suivantes. La tension simulée côté radio culmine à 3,29004 V sur cet intervalle. Entre 780 et 790 µs elle varie de 3,28714 à 3,28876 V. Le déséquilibre de charge intégré reste inférieur à 0,045 % sur chaque fenêtre analysée. Ces résultats dépendent du modèle Direct sans inductances locales de découplage.
