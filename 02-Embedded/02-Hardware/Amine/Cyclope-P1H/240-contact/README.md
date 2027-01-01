# H240 · Masse et chaleur au contact

**Conserver la plaque compacte comme témoin d’essai.** Aucun des cinq montages H74 ne permet de garantir les 50 g dans l’enveloppe haute H231, même avec le pack de 23 g. À 35 °C ambiants, la puissance à cinq images par seconde dépasse la capacité calculée d’évacuation de la coque. La priorité est de réduire l’énergie par image et de mesurer la masse réelle du pack équipé, du PCBA et de la coque. Aucune suppression d’isolant ou de protection.

## Masse à périmètre constant

Le [budget](Masse.csv) reprend le cas PCBA à 9,135 g avant corrections de [H231](../231-decision/Masse.csv), incertitude de pesée de 0,1 g déjà comprise dans le produit. Seule la différence entre les trois postes thermiques de [H74](../74-masse/postes.csv) est appliquée. Les masses nominales concernent l’ensemble thermique seul. Les masses produit sont les bornes hautes modélisées avec cuivre interne de 18 µm. La colonne 35 µm du fichier ajoute le scénario H230. Le calcul utilise X5.5 de 105,5 × 30 × 17 mm, soit +5,5 / +1 / +1 mm face à la coque d’origine. Ce dépassement reste à arbitrer.

| Montage avec retour | Plaque, pâte et isolant nominal / maximal | Produit pack 23 g | Produit pack 27 g |
|---|---:|---:|---:|
| Aucun, témoin théorique | 0 / 0 g | 50,339 g | 54,339 g |
| 25 × 13 × 0,30 mm | 0,828 / 1,222 g | 51,561 g | 55,561 g |
| 25 × 13 × 0,50 mm | 1,044 / 1,444 g | 51,783 g | 55,783 g |
| 32 × 16 × 0,30 mm | 1,134 / 1,647 g | 51,985 g | 55,985 g |
| 32 × 16 × 0,50 mm | 1,461 / 1,981 g | 52,320 g | 56,320 g |

Le retrait intégral laisserait encore 0,339 g à gagner dans le cas 23 g. Avec la compacte, le pack protégé avec sonde hors faisceau doit rester sous 21,439 g si tous les autres plafonds restent inchangés. Le faisceau et la pince sont déjà comptés séparément. Aucune des masses de catalogue ne garantit cette limite sur un lot.

## Simulation sur deux heures

Les [144 scénarios](Cycles.csv) rejouent les quatre phases Capture_TX de [H232](../232-courant/README.md) dans le réseau à huit nœuds de H74. Exemple J à 3,70 V et 140 mΩ, résistances du cuivre calculées à 70 °C, ambiance 35 °C, contact de référence à 34 °C. La température du cuivre est imposée pour les pertes électriques. Les températures thermiques ci-dessous sont celles des nœuds du modèle. La puissance moyenne est de 375,59 mW. Les charges sont imposées malgré les défauts IO indiqués dans le fichier.

| Montage | WROOM | Point local | Côté peau | Cellule |
|---|---:|---:|---:|---:|
| Sans ensemble thermique | 48,55 °C | 38,98 °C | 39,90 °C | 40,81 °C |
| Compacte, contact ajusté | 45,10 °C | 41,06 °C | 39,35 °C | 40,18 °C |
| Compacte, vide de 0,35 mm | 46,68 °C | 40,16 °C | 39,58 °C | 40,42 °C |
| 32 × 16 × 0,50 mm, ajusté | 44,75 °C | 41,24 °C | 39,35 °C | 40,21 °C |

Le [premier franchissement](Franchissement.csv) de la cible exploratoire de 37,35 °C est observé au point local à 153,2 s en J et 154,0 s en P. À cet instant la cellule est à 35,43 °C en J. Sa sonde seule ne prouve donc pas la température de la façade. À 25 °C en J le maximum des trois surfaces atteint 32,40 °C avec la compacte. Les cibles internes H78 ne sont pas des limites réglementaires. Aucune durée de port autorisée n’est déduite de ce calcul.

## Suffirait-il de mieux étaler la chaleur ?

Même en supposant les trois surfaces uniformément à 37,35 °C, les conductances externes de H74 évacuent seulement 159,35 mW vers l’air à 35 °C et 51,54 mW vers le contact à 34 °C. Le [plafond stationnaire](Evacuation.csv) de 210,89 mW laisse **164,70 mW à réduire en J**, soit 43,85 % de la puissance modélisée. À cinq images par seconde, le budget global est donc au plus 42,18 mJ par image, attente comprise, contre 75,12 mJ simulés. Pour la cible plus stricte de 35,56 °C, il tombe à 12,39 mJ. Ces plafonds optimistes ne garantissent pas la répartition des températures.

Sur deux heures, maintenir toutes les surfaces sous 37,35 °C dans ce réseau imposerait de stocker au moins 1 186 J en J. Après déduction du stockage des surfaces, les autres nœuds devraient s’échauffer en moyenne pondérée de 41,44 K au moins. Une simple redistribution interne est donc insuffisante dans le modèle actuel. Le calcul exclut les pertes de fuite numériques et suppose toute la puissance source dissipée dans le produit, émission radio comprise.

Le [calcul de cadence](Cadence.csv) conserve 40 ms de capture et 20 ms de transmission par image, en allongeant l’attente à 5 mA côté WROOM. En J avec la compacte, à 35 °C, le maximum théorique à puissance moyenne est 1,82 image/s pour 37,35 °C et 0,29 image/s pour 35,56 °C. Ces chiffres ne valent pas décision de ralentir le produit. Mesurer en priorité l’énergie par capture utile, la durée de transmission après recadrage et la consommation d’attente. Contrôler ensuite les deux orientations sur mannequin instrumenté, y compris les défauts de contact thermique et la charge étudiée séparément en H231.

## Reproduction et limites

Sous jetable.py à priorité basse, exécuter `python3 cpu.py couplage python3 couplage.py`. Le [calcul](couplage.py) retrouve les 32 résultats LTspice H78 à moins de 0,00005 °C. Les transitions affines exactes du modèle linéaire sont composées sur 36 000 cycles de 200 ms. Les résultats de fin de phase du dernier cycle s’écartent de moins de 0,011 °C du calcul à puissance moyenne. Les franchissements sont échantillonnés en fin de cycle. Cette concordance numérique ne qualifie ni les résistances de contact, ni la convection, ni la géométrie portée. [Journal CPU](ChargeCPU.csv) et [AMDEC](AMDEC.csv).
