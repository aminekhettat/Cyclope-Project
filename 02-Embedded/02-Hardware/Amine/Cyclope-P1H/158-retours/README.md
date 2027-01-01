# H158 · Retours communs de la caméra

**Décision.** Garder [H156 Angle](../156-distribution/Angle/Cyclope.kicad_pro) comme référence et [H157](../157-camera/Essai/Cyclope.kicad_pro) comme candidat à mesurer. Le calcul à plusieurs ports confirme que les pistes élargies seules ne garantissent pas 2,70 V. Aucune modification du PCB ou des seuils. [Limites du banc et du module](../157-camera/README.md).

## Résultat aux broches

Cas sans émission simultanée, cellule de 140 mΩ à 3,32 V à vide, cuivre à 70 °C et boucle J2 plus nappe de 80 mΩ à 25 °C. Le profil Fiche reprend les charges de travail du capteur de H157. Capture et Pointe représentent deux sollicitations hypothétiques plus élevées. La cible système IO reste 2,70 V.

| Carte et charge | SYS en V | IO module en V | Plus faible alimentation IO locale en V | Cœur module en V |
|---|---:|---:|---:|---:|
| H155 Fiche | 3,2047 | 2,7020 | 2,7054 | 1,4510 |
| H156 Angle Fiche | 3,2063 | 2,7020 | 2,7054 | 1,4510 |
| H157 Fiche | 3,2063 | 2,7028 | 2,7062 | 1,4514 |
| H157 Capture | 3,1918 | 2,6985 | 2,7035 | 1,4465 |
| H157 Pointe | 3,1488 | 2,6651 | 2,6760 | 1,4383 |

[432 cas statiques](Marges.csv). Avec TX simultané sur H157, SYS tombe à 3,0606 V pour Fiche. Sans TX et avec la boucle longue de 250 mΩ, IO atteint 2,6952 V. Pour la charge de travail, la réserve IO est donc insuffisante pour absorber une incertitude de 5 mV. Le récepteur critique dépend du profil. Le calcul est conditionnel à la tenue des ALDO et au fonctionnement de U3. Les nombres hors domaine servent à identifier des cas à exclure.

## Modèle à plusieurs ports

[ports.py](ports.py) prolonge le solveur de [H156](../156-distribution/cuivre4.py). Chaque colonne est obtenue par injection de 1 A de Plus vers Moins au port correspondant. Une ligne donne la tension à ce port pour chaque injection, en mV. La matrice en mΩ permet de calculer en une multiplication les chutes signées sous courants simultanés. La perte résistive totale du réseau vaut la somme des produits tension × courant avec ces signes. La colonne P_mW dans les extractions est le bilan par injection unitaire. Les courants des broches regroupées sont égaux par hypothèse.

- [GND](156-GND-0.14.csv) distingue le retour du capteur, celui du TLV75515 et ceux de U95, U96, U97, U109 et U161. La tension du cœur inclut la différence entre le zéro local de U153 et J2.10. On vérifie à chaque calcul que la chute J2.10 vers U1.41 est la somme des chutes via U3.8.
- Le retour V33 de chaque traducteur est décomposé en deux trajets vers U1.41 puis vers U3.8, de sens inverse à la référence buck sur le second trajet. [V33](156-V33-0.11.csv) et [VSYS](156-VSYS-0.04.csv) incluent les termes mutuels. Le courant d'entrée de U3 est résolu itérativement avec la charge constante, la batterie et le complément USB selon H156. Le retour de nappe partagé entre IO et cœur est compté une seule fois.
- [DOVDD H156](156-DOVDD-0.04.csv) et [H157](157-DOVDD-0.04.csv) modélisent cinq charges logiques distinctes. Les ports supplémentaires imposent des contacts équipotentiels même sans courant externe. Cette convention explique une partie de l’écart de 2,01 % sur le trajet J2 de H157 face au modèle précédent. L'écart de modèle doit être distingué de la variation du maillage.
- [Contrôles](Controle.csv) sur deux maillages par matrice, réciprocité, positivité à l'arrondi près, bilan Joule et conservation des courants. L’écart maximal sur les tensions des 432 cas est de 0,157 mV entre les deux maillages. Il ne couvre ni les dispersions physiques ni les rafales transitoires. Les profils de H155 et H156 partagent ces quatre réseaux. H157 conserve les plans, les trajets V33 et VSYS et reprend les [six résistances ajustées](../157-camera/Comparaison.csv) et sa propre matrice DOVDD.

## Résistance admissible de la liaison

[48 analyses de sensibilité](Enveloppe.csv). Répartition de base de la charge auxiliaire IO de 30 % par traducteur et 5 % par porte. Les cinq autres répartitions concentrent chacune toute cette charge en un seul point pour explorer la sensibilité. Le courant côté V33 reste réparti également entre traducteurs. La mesure à réaliser doit inclure contacts, nappe et retour avec les deux rails chargés.

Sur H157 Fiche sans TX, pour l'ensemble des répartitions testées, le budget de boucle à 25 °C pour IO seul est de 136,4 mΩ sur batterie et 121,4 mΩ à 1 A USB autorisé. Avec une garde supplémentaire de 5 mV, il tombe à 24,6 et 9,5 mΩ. La logique locale peut alors elle-même manquer de marge. Le profil Capture sur batterie donne seulement 51,8 mΩ sans garde. Une valeur négative signifie que même une liaison idéale ne résout pas la chute. Ces budgets IO ne garantissent ni le cœur ni les autres seuils. Le filtre des [charges](charges.py) contrôle les minima retenus et marque les cas où SYS tombe sous 3,20 V.

Pour reproduire depuis ce dossier dans jetable.py, utiliser `bash suite.sh`, puis `python3 cpu.py charges python3 charges.py` et `python3 cpu.py enveloppe python3 envelope.py`. Le [journal CPU](ChargeCPU.csv) couvre les admissions et la surveillance. Les matrices existantes sont conservées. Pour une nouvelle géométrie, travailler dans une nouvelle révision.

## Contre-calcul LTspice au plateau

Les [circuits H156](R156.cir) et [H157](R157.cir) intègrent les matrices GND, DOVDD et V33 dans le banc de H157. Le [générateur](generer.py) retire les ports mathématiquement redondants, exprime les tensions de masse par rapport à U1.41 puis inverse les matrices. Les termes diagonaux sont réalisés par des résistances et les autres par des sources de courant commandées. Le [premier essai écarté](ecartes/R156.txt) utilisait uniquement des sources commandées et LTspice signalait des nœuds flottants.

Le modèle TI du TLV75515P est le même que dans H157. Courants de retour imposés du côté batterie et convertisseur sur le plateau du profil Fiche sans émission. Le banc reproduit les charges locales en régime établi, pas la régulation AXP ou la dynamique d’entrée du TPS63802. La nappe est modélisée à 94,144 mΩ, très proche des 94,148 mΩ du calcul à 70 °C. Les tensions de départ sont de 2,716 V et 3,094 V. Les ponts ADC sont raccordés à la référence du module WROOM.

[Journal H156](R156.txt), [journal H157](R157.txt) et [contre-calcul à 14,5 ms](Recoupement.csv). Les écarts absolus sont inférieurs à 0,05 mV pour les deux tensions 2,8 V, la logique, la radio et les masses. Les deux méthodes utilisent les mêmes paramètres physiques. Leur accord valide la traduction numérique, sans établir la justesse physique. Le modèle TI donne 34,38 mV de plus au cœur que la source basse de 1,47 V de l’étude de tolérance. Ne pas créditer ce supplément en production.

La tension IO minimale entre 14 et 15 ms passe de 2,70189 à 2,70276 V. Il reste moins de 3 mV au-dessus de la cible. Reproduire après extraction par `python3 cpu.py generation python3 generer.py`, `python3 lancer.py` puis `python3 cpu.py verifier python3 verifier.py`. Le [lanceur](lancer.py) relit le journal de H156 et les empreintes des modèles avant lancement. Le [contrôle](verifier.py) compare les 44 mesures et vérifie les matrices.

## Budget de courant des circuits alimentés par IO

[72 recherches du plafond](Plafonds.csv) à source 3,32 V, cellule 140 mΩ, cuivre 70 °C et boucle 80 mΩ à 25 °C, sans émission simultanée. Le [solveur des rappels](rappels.py) ajoute cinq contacts réels aux ports DOVDD, dont R110.1 et R24.2, R25.2, R38.2, R39.2. Les deux premières tentatives d’extraction signalées en erreur dans le journal CPU proviennent du nom du dictionnaire et du contact de R110. Les quatre extractions corrigées sont complètes. Reproduction par `bash rappels.sh` puis `python3 cpu.py plafonds python3 plafond.py`. Les résultats initiaux Marges, Enveloppe et Recoupement ont été régénérés à l’identique après cette extension.

En capture, PWDN est bas. R39 débite donc vers GPIO13 à travers Q2. R38 et R110 sont supposées relâchées. À l’état bas imposé pour les deux fils SCCB, les rappels R24 et R25 s’ajoutent, soit trois fois 2,716 V / 1 485 Ω, ou 5,487 mA. Il s’agit d’une majoration au coin bas étudié, avec drain idéal et résistances à −1 %. Pour le scénario Acquittement, le capteur absorbe le courant de R25 par la nappe et son retour partagé. La combinaison des deux lignes basses représente le recouvrement possible avant l’échantillonnage et non tout le cycle de bus.

Le [calcul de plafond](plafond.py) déduit les rappels du budget total des auxiliaires, sans les compter deux fois. Il varie le courant restant sur les cinq circuits logiques selon la répartition de base, en conservant la consommation côté V33. La garde de 5 mV est une hypothèse de banc. Un champ vide signifie que les seuls rappels empêchent déjà de satisfaire le critère à charge capteur imposée.

| Profil Fiche avec garde de 5 mV | Logique maximale H156 | Logique maximale H157 |
|---|---:|---:|
| Batterie et bus au repos | 8,68 mA | 10,34 mA |
| USB autorisé à 500 mA et acquittement | 3,50 mA | 4,98 mA |

Sur H157 Capture et batterie, la marge avec 5 mV de garde est déjà de −0,32 mV sans courant logique supplémentaire, bus au repos. Les 18 mA auxiliaires totaux des essais précédents sont une hypothèse à vérifier. Mesurer séparément la composante continue des rappels et le courant dynamique des trois TXU, U109 et U161 à cadence réelle. Planifier les accès SCCB hors rafale vidéo si le module l’autorise. Même un report complet de ces accès ne suffit pas à valider le scénario Capture. Ne pas diminuer le courant des rappels par changement de résistance sans revalider les fronts.
