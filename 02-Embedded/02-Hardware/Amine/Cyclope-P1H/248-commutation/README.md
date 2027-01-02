# H248 · Essai à commutation du TPS63802

**Banc en cours de qualification.** Le premier lancement concerne uniquement H227. Les trois autres circuits sont préparés pour le même essai. Le succès du calcul du point de repos ne suffit pas pour conclure à la stabilité.

| Circuit | Géométrie | Valeurs |
|---|---|---|
| [U3H227](U3H227.cir) | H227 intacte | H227 |
| [U3V1](U3V1.cir) | H245 V1 | H227 |
| [U3C22](U3C22.cir) | H245 V1 | C22 seul à 1 µF |
| [U3V2](U3V2.cir) | H245 V2 | C7, C8 et C22 à 1 µF sur les réseaux simulés |

## Périmètre

Le modèle transitoire Texas Instruments adapté dans P1F est identifié par le SHA-256 du [lanceur](lancer.py), identique à [H07](../07-conversion/README.md). L’adaptation XNOR et les avertissements concernant le coefficient d’émission de certaines diodes imposent une vérification numérique. Le modèle actif ne constitue pas un essai du composant réel. Le calcul à température de simulateur par défaut utilise les résistances de cuivre J à 70 °C.

Le [générateur](banc.py) reprend le pont R9 de 280 kΩ, R10 de 49,9 kΩ et la résistance de rappel R11 de 100 kΩ vers V33. MODE est à la masse. Le niveau PG observé ne comprend pas les autres circuits susceptibles de forcer PG_MR. La bobine de 470 nH reprend les 40 mΩ de H07 auxquels s’ajoutent 4,937 mΩ de cuivre LX. Le modèle de bobine ne traite ni saturation ni dérive thermique.

Les trois branches d’entrée utilisent la matrice inductive [H245](../245-cem/README.md). La sortie et le WROOM reprennent les neuf boucles signées de [H246](../246-v33/README.md). Les courants des condensateurs sont orientés vers les ports de charge. La liaison va de U3 vers le WROOM. Chaque inductance propre de découplage inclut 0,5 nH d’ESL. Chaque paire reprend M divisé par la moyenne géométrique des deux inductances propres complètes. Les condensateurs sont supposés à 50 % de leur valeur et 20 mΩ d’ESR. Les couplages entre entrée et sortie et les retours communs hors matrices restent à caractériser.

SYS vaut 3,32 V à vide pour ce cas de comparaison. La résistance amont de 90 mΩ est une hypothèse choisie pour approcher les 190 mΩ totaux de H07 avec le cuivre J recalculé. L’inductance de source de 20 nH reste hypothétique. La dynamique de l’AXP et la batterie ne sont pas incluses. La charge radio passe de 95 à 355 mA en 100 ns et reste haute pendant 100 µs. Les charges auxiliaires regroupées à U3 passent de 100 à 120 mA, d’après les deux paliers H232. La chronologie rapproche volontairement les fronts. La charge est réduite sous 2,8 V. Ce montage reproduit une sollicitation de V33. Il ne valide ni le séquencement DOVDD, AVDD et DVDD ni le fonctionnement du module caméra.

## Critères de lecture

Comparer les tensions au module et à U3, le minimum VIN, le courant crête de L1, le retard PG, la surtension au relâchement et l’ondulation finale de 780 à 800 µs. Les moyennes de puissance de 650 à 700 µs incluent les échanges d’énergie avec les condensateurs. Leur rapport seul ne prouve pas le rendement stationnaire. La résistance de liaison H246 représente une boucle complète isolée, différente de l’injection à retours simultanés H232. Les tensions absolues des deux modèles ne se cumulent pas.

Sous jetable.py à priorité basse, générer par python3 cpu.py banc python3 banc.py, puis exécuter python3 lancer.py U3H227. Les autres noms de circuits sont admis individuellement après examen du pilote. Le lanceur protège les preuves existantes, vérifie le modèle et limite les fils LTspice au cœur sélectionné. Conserver les avertissements et distinguer l’absence de convergence d’une défaillance électrique. Mesurer ensuite les points de fonctionnement côté abaisseur et élévateur ainsi qu’à la transition. Un transitoire unique ne donne ni marge de phase ni garantie en production.

Le [contrôle indépendant des quatre circuits](Controle.csv) relit les valeurs d’inductance et les coefficients K depuis les fichiers .cir. Les huit matrices reconstruites sont définies positives et l’écart maximal aux matrices H245 et H246 est inférieur à 0,00000000005 nH. Les valeurs de R9 à R11 et la capacité effective des onze branches ont été comparées à la nomenclature de chaque essai. Les sources, le modèle et les douze commandes de mesure sont identiques entre les quatre fichiers. Exécuter python3 lecture.py verification python3 verifier.py pour rejouer ce contrôle. Il ne valide ni le contenu du modèle actif ni la convergence LTspice.

## Pilote H227 · Anomalie de démarrage avant la charge

**Suspendre le classement des variantes par ce banc.** Sur les [500 premières microsecondes](U3H227-demarrage.csv) du pilote, la sortie culmine à 64,09 mV, puis reste entre 14,77 et 15,03 mV de 480 à 500 µs. PG ne franchit pas 2 V sur cette fenêtre. L’application de charge commence seulement à 550 µs. Tant que la sortie est inférieure à 2,8 V, la loi de limitation de charge empêche de représenter les paliers demandés.

Les [points autour des extrema](U3H227-pointes.csv) situent VIN à −0,588 V à 308,773657 µs puis à 54,475 V à 308,824090 µs, avec une crête de courant de 1,040 A sur L1. Les points adjacents au maximum de tension sont séparés de quelques dizaines de picosecondes. La commutation et les branches inductives rendent la réponse très sensible aux capacités parasites directement aux broches. Le macro-modèle ne fournit pas de preuve de validité sur cette échelle de temps. Ne pas employer ce maximum comme tension physique de conception ni pour dimensionner une protection. Une erreur numérique, un manque d’amortissement ou une incompatibilité de modèle restent à départager.

Les scripts demarrage.py et pointes.py lisent la trace LTspice compressée en cours, après vérification de l’identité binaire du circuit, des colonnes et de la monotonie des temps. Les deux fichiers ne couvrent que la fenêtre initiale. Conserver le calcul intégral pour comparer les extrema aux commandes de mesure. Le [témoin H250](../250-temoin-u3/README.md) isole la contribution du réseau inductif des condensateurs.
