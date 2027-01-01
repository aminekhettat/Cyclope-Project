# H165 · Lecture des deux alimentations amont

**Garder [H164](../164-diodes/README.md) comme référence cuivre. La [copie Mesure](Mesure/Cyclope.kicad_pro) est une proposition de quatre changements de valeur.** La mesure avant les interrupteurs reste un diagnostic. Elle ne confirme ni leur fermeture ni la tension de la caméra au bout de la nappe.

## Défaillance recherchée

GPIO2 observe AL1 à travers R35 et R37. GPIO3 observe AL2 à travers R36 et R26. Le [câblage](../154-chgled/connexions.csv) ne montre aucun condensateur sur ADC_IO ou ADC_A. C22 est sur V33. Le pont 10 kΩ / 10 kΩ utilise des [C25744 à ±1 %](https://jlcpcb.com/partdetail/C25744). Les deux erreurs opposées donnent un gain de 0,495 à 0,505. À 2,8 V, multiplier par deux donne une erreur de ±28 mV avant l’ADC.

Le [guide du S3](https://documentation.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html) demande de rester à 1,4 V ou moins, ou au-dessus de 2 V, pendant les 5 ms qui suivent le franchissement de 75 % de VDD par CHIP_PU. Avec un rail déjà établi à 2,884 V, la broche atteint 1,45642 V. Retarder la première activation après le démarrage ne couvre pas un reset avec ALDO maintenu. La configuration usine AXP et les formes d’onde de CHIP_PU restent inconnues.

Le [choix du JTAG par GPIO3](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/jtag-debugging/configure-other-jtag.html) dépend de STRAP_JTAG_SEL. Le débogage externe entrerait en conflit avec REQ_IO, REQ_A, REQ_D et BTN3 sur GPIO39 à GPIO42. Garder le débogage USB et vérifier le profil effectif. Aucune modification des eFuses.

## Trois options

| Version | Haut / bas en kΩ | Maximum ADC à 2,884 V | Courant à 2,8 V par pont |
|---|---|---:|---:|
| H164 | 10 / 10 à 1 % | 1,45642 V | 140 µA |
| Rapport inchangé | 10 / 10 à 0,1 % | 1,44344 V | 140 µA |
| H165 | 24,9 / 10 à 0,1 % | 0,82754 V | 80,23 µA |

La [BOM de la copie](BOM.csv) reprend pour R35 et R36 la valeur de R4 [C852664](https://www.lcsc.com/product-detail/C852664.html), et pour R37 et R26 celle de R16 et R18 [C190095](https://jlcpcb.com/partdetail/YAGEO-RT0402BRD0710KL/C190095). Quatre résistances 0402 remplacées, aucune ligne de référence nouvelle. Stock PCBA et coût à confirmer, le référencement LCSC seul ne réserve pas les pièces chez JLCPCB. Le gain cumulé de 119,54 µA n’existe que lorsque les deux sorties sont à 2,8 V. Ce n’est pas un gain de veille démontré.

## Preuves et limites

Deux transitoires LTspice regroupent chacun 54 réseaux RC indépendants. Pour chaque tolérance opposée, le rail est déjà établi, monte à 1 ms ou monte à 7 ms, avec une rampe de 200 µs. L’origine représente le franchissement de CHIP_PU. Les 10 pF modélisent une hypothèse parasite. Les 100 nF représentent une option de filtrage absente du schéma. Les [résultats H164](Mesures.csv) montrent 8 cas sur 18 dans la plage à éviter au reset avec rail actif et 8 sur 18 avec montée précoce. Le cas exactement à 1,4 V ne laisse aucune marge. Les [résultats H165](Ratio.csv) restent sous 0,861 V jusqu’à 3 V, sans modèle de fuite, d’échantillonnage, de protection interne, de rebond de masse ou de température. Aucune conclusion sur l’injection lorsque V33 est absent.

Le [premier essai trapézoïdal](trap/Diviseurs.txt) produisait une surélévation numérique de plusieurs dizaines de µV. Les journaux [pont initial](Diviseurs.txt) et [nouveau rapport](Ratio.txt) utilisent Gear avec tolérance relative de 10⁻⁶. La relecture analytique corrige l’origine de la décroissance à la fin de rampe. L’écart maximal aux trois observables est inférieur à 5 µV. La colonne Zone_interdite utilise la réponse RC analytique monotone pour ne pas classer les artefacts numériques autour de 1,4 V. Ce sont des écarts de calcul et non la précision physique de l’ADC.

Avec 100 nF, la constante de temps nominale passe de 0,50 à 0,713 ms. Un échelon de 3 V exige environ 4,57 ms pour ramener le résidu d’établissement seul sous 5 mV sur H165. Un délai de 500 µs après la rampe est insuffisant. Il faut distinguer établissement initial et observation de stabilité. Un condensateur chargé peut aussi masquer temporairement une coupure. Ne pas l’ajouter sans réexaminer l’arrêt et les défauts.

### Décision par intervalle

La [fiche ESP32-S3, tableau 5-6](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf#page=66) donne des conditions de mesure avec 100 nF, entrée continue, 25 °C et Wi-Fi coupé. Les erreurs après calibration prises pour les calculs sont ±10 mV à ATTEN2 et ±6 mV à ATTEN1. Ces conditions ne sont pas démontrées ici. ATTEN0 ne couvre pas le cas 3 V de H165. Les [seuils exploratoires](Seuils.csv) supposent une référence de masse commune et une conversion exacte du rapport nominal. Ils ne couvrent pas les dérives, l’arrondi ou le bruit de conversion en fonctionnement.

Sur H164, une tension de 2,690 V peut être reconstruite à 2,7369 V, et 2,910 V à 2,8609 V. Ces [contre-exemples](Decisions.csv) passeraient la fenêtre amont de H157 avec une erreur supposée de 5 mV. La [routine de banc](intervalle.hpp) exige une lecture stabilisée et qualifiée. Elle teste les deux gains extrêmes sans arrondi favorable et ne commande aucune sortie. Les [essais hôte](Fenetre.csv) parcourent 1 101 codes entiers par budget d’erreur et huit combinaisons extrêmes par code. À ±7 mV au GPIO, par exemple ±6 mV plus 1 mV d’arrondi, seuls 787 à 818 mV inclus sont compatibles avec un rail compris entre 2,716 et 2,884 V. À ±25 mV la fenêtre est vide.

Le firmware de production doit distinguer les révisions, conserver la mise en sécurité en cas de donnée invalide et mesurer séparément l’aval des trois voies. Aucun portage firmware n’a été réalisé. Les défauts de [H160](../160-sections/Chronologie.md) restent ouverts. Vérifier également l’incidence des rails maintenus après reset et des retours lorsque le WROOM est hors tension.

### Vérification KiCad

L’[audit de nomenclature](audit.py) compare les 166 emplacements, valeurs, références et empreintes au schéma. Le symbole #FLG01 reste hors nomenclature. On compte 135 composants CMS codés sous 50 références, R33 non montée et 30 points de test. L’objectif historique de réduction de BOM reste ouvert. Le cuivre est identique après neutralisation des seuls champs de valeur modifiés. Les 318 vias et le budget masse de H164 restent la base de travail. [ERC](erc.json), connexions manquantes et parité à zéro. [106 écarts de référence](reference.json) sur les mêmes objets que H164. Zéro sur [expérimental](experimental.json), [0,1016](1016.json), [0,11](110.json) et [retrait 0,30](030.json).

Depuis une copie avec les dépendances des étapes précédentes, sous jetable.py à priorité basse, exécuter `bash suite.sh`, `bash kicad.sh`, `bash hote.sh` puis `python3 cpu.py nomenclature python3 audit.py`. Les transitoires archivés sont réutilisés si leur empreinte correspond. Les [mesures CPU](ChargeCPU.csv) tracent les admissions et suspensions. Voir l’[AMDEC](AMDEC.csv) avant tout choix.
