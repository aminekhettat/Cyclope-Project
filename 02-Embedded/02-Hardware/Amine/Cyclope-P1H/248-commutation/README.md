# H248 · Essai à commutation du TPS63802

**Réserve H271.** Le banc utilise une liaison U3 vers U4 de 176,04 mΩ en J. La [correction du trajet de masse](../271-banc/README.md) donne 114,76 mΩ. Conserver ces résultats comme témoins historiques.

**Pilote H227 terminé, démarrage du modèle en échec.** Les trois autres circuits sont préparés et leur lancement reste suspendu au diagnostic H250.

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

## Origine de la pointe et courant effectivement demandé

Le [relevé de charge](U3H227-paliers.csv) explique pourquoi le pilote ne peut pas servir au classement. Entre 600,1 et 700 µs, les deux charges commandent ensemble 475 mA. La limitation sous 2,8 V ramène le courant effectivement appliqué entre 1,477 et 2,314 mA sur les échantillons enregistrés, soit moins de 0,49 % de la demande. La commande de puissance sortie du fichier .cir multiplie par la consigne. Rejeter sa valeur dès que la limitation intervient.

[Reconstruction de l’entrée](U3H227-Impulsion.csv). Le courant fourni au port VIN est la somme du courant de source et des trois courants de condensateurs orientés vers VIN. Pour les retrouver, flux.py impose la tension LTspice par morceaux linéaires aux trois branches RLC couplées. Le calcul propage l’état par exponentielle matricielle. Les conditions initiales supposent les condensateurs chargés à la tension de source et des courants nuls. Les trois départs à 280, 300 et 307 µs concordent à moins de 1 µA sur la fenêtre d’intérêt.

| Grandeur | Avant le maximum de VIN de 117,95 ps | Après le maximum de VIN de 115,10 ps |
|---|---:|---:|
| Courant reconstruit au port VIN | 1,04184 A | 0,00357 A |
| Courant L1 simulé | 1,04021 A | 1,03953 A |

Le [bilan de flux](U3H227-Flux.csv) sur ces 233,05 ps donne −4,38234 V·ns pour la variation de courant dans les 20 nH de source multipliée par leur inductance. L’intégrale de la tension de cette inductance après retrait de la chute résistive donne −4,38284 V·ns. L’écart de 0,0114 % confirme la cohérence interne de cette branche. Le temps de descente interpolé entre 90 et 10 % du courant reconstruit est de 99,5 ps. Cette durée dépend du macro-modèle et des points enregistrés avec compression. La pente physique du circuit intégré reste inconnue.

### Sensibilité à la commutation

[105 calculs linéaires](Sensibilite.csv) appliquent une diminution de courant de 1,03827 A en rampe autour d’un état figé, puis maintiennent la perturbation 20 ns. À haute fréquence, les trois branches couplées en parallèle avec les 20 nH de source donnent 4,206 nH en H227 et 3,916 nH en V1 et V2. Les tensions ci-dessous sont des variations positives maximales du modèle linéaire. Elles ne constituent ni des tensions absolues ni une mesure du composant.

| Rampe complète | H227 sans capacité directe au port | H227 avec 100 pF hypothétiques directement au port |
|---|---:|---:|
| 124,4 ps, même durée 90–10 % | 35,12 V | 6,73 V |
| 1 ns | 4,39 V | 6,09 V |

À 5 ns sans capacité directe au port, les pics sont de 0,907 V sur H227, 0,849 V sur V1 et 0,831 V sur V2. La sensibilité montre qu’une capacité directement au port peut créer une oscillation et accroître le pic pour certains fronts. Elle ne justifie aucun ajout physique. Les 10 à 500 pF balayés sont des hypothèses de sensibilité, distinctes des capacités de carte et sans valeur attribuée au fabricant. L’écart maximal entre deux pas de calcul est de 4,71 mV. La rampe uniforme ne reproduit pas la pente instantanée maximale de l’événement LTspice.

Conserver les témoins H250 et demander, avant validation, la plage de validité fréquentielle du modèle et les caractéristiques de commutation au boîtier. Relever VIN directement entre les pastilles 10 et 8 de U3 avec une boucle de mesure courte après autorisation. Comparer les bandes passantes et les traces à charge réelle équivalente.

### Traçabilité

Les scripts demarrage.py, pointes.py, flux.py et paliers.py prennent le chemin de la trace .raw vivante en argument. Les tableaux dérivés conservent les points utiles après nettoyage des temporaires. Le script sensibilite.py rejoue le balayage à partir de ces tableaux et des fichiers .cir seuls. Exécuter chaque commande sous jetable.py à priorité basse via python3 lecture.py suivi du libellé et de la commande python3 correspondante.

## Résultat terminal du pilote

Le [journal LTspice](U3H227.txt) couvre 800 µs simulées, avec 768,575 secondes d’exécution. Le solveur a terminé. Le contrôle final du lanceur a rejeté le lot car la mesure pgon a échoué. Les onze autres commandes ont produit des valeurs. Le maximum de sortie avant 550 µs est de 64,091 mV et la crête de L1 de 1,04023 A. Ces extrema recoupent les points sauvegardés avant 500 µs. Le minimum au WROOM sur le palier fort tombe à 8,664 mV. Entre 780 et 800 µs la tension reste comprise entre 7,314 et 7,585 mV. L’échec est établi pour ce banc uniquement.

La [qualification](Qualification.csv) recense chaque mesure et garde l’échec explicite, sans relancer la simulation. La colonne Preselection vaut zéro quand PG manque ou qu’une mesure de tension aux paliers montre la limitation. Même lorsqu’elle vaut un, vérifier les traces et les intervalles non couverts avant toute comparaison. Rejouer python3 lecture.py journal python3 bilan.py U3H227 depuis ce dossier. Ajouter les témoins terminés en arguments. Le journal de suivi CPU porte le code de sortie du simulateur. La décision électrique est distincte.
