# H273 · Fronts du courant d’entrée du TPS63802

**Conserver H227. Aucune des trois cartes n’est qualifiée sur VIN.** Les durées de conduction et les pertes à haute fréquence peuvent inverser le classement des cartes. Les pics qui suivent sont des essais de sensibilité sur un réseau passif. Ils ne constituent pas une observation de surtension sur un TPS63802. Le modèle à commutation complet de [H248](../248-commutation/README.md) reste en échec.

## Limites à vérifier

La [fiche TI, page 5](https://www.ti.com/lit/ds/symlink/tps63802.pdf#page=5) indique VIN strictement au-dessus de 1,8 V avant PG, puis une plage de fonctionnement de 1,3 à 5,5 V. Les limites absolues de VIN sont −0,3 et 6 V. L’exception transitoire des broches L1 et L2 ne s’étend pas à VIN. Le critère de démarrage est appliqué aux deux frontières de fonctionnement, sans tolérance sur la durée passée en dehors. Les égalités avec le seuil bas ne donnent aucune marge.

## Ce qui fait évoluer le diagnostic

Le [courant reconstruit dans H248](../248-commutation/U3H227-Flux.csv) diminue de 1,03827 A en 233 ps entre les deux points choisis. Le banc prend cette variation comme amplitude d’essai, identique sur chaque carte. Il reprend les trois condensateurs d’entrée à 50 % de leur capacité nominale, ESR de 20 mΩ, les inductances propres et mutuelles du placement concerné, la source de 20 nH et la résistance série de H248. Il exclut le régulateur, son écrêtage éventuel et le retour radio. La correction de H271 ne touche donc aucun élément de ce banc. Cport représente une capacité hypothétique entre les broches 10 et 8. Elle ne figure pas dans la nomenclature.

Le [premier balayage](Impulsions.csv) applique une montée et une descente linéaires de même durée, séparées de 20 à 200 ns entre débuts de fronts. Il part du repos. Sur 1 890 cas à 3,20, 3,32 et 4,40 V, les tensions sont observées pendant 400 ns, y compris les deux côtés de chaque changement de pente lorsque Cport est nulle. L’[agrégation](Limites.csv) indique les minima et maxima par groupe de 30, ainsi que l’amplitude limite issue de la linéarité à forme fixée. Les valeurs hors plage du modèle linéaire signalent son domaine de validité insuffisant pour conclure sur la contrainte réelle.

Avec 4,40 V et des fronts de 10 ns, le premier balayage plafonne à 5,995 V sur H227. La [recherche plus fine](Decalage.csv) conserve les fronts de 10 ou 20 ns et examine les intervalles par pas de 10 ps entre 20 et 200 ns, pour quinze valeurs de Cport de 10 à 500 pF. La superposition de deux rampes opposées permet de chercher les extrema de chaque fenêtre par maximum glissant. Passer de 20 à 10 ps change les extrema de moins de 0,241 mV. Cela ne borne pas les capacités intermédiaires ni les durées hors fenêtre.

### Même sollicitation sur les trois cartes

Les trois lignes ci-dessous reprennent les maxima de chaque carte sur la grille fine à fronts de 10 ns. La [vérification LTspice](Controle.csv) rejoue chacun de ces couples sur les trois modèles, sur les 100 premières ns après le premier front. Les tensions indiquées sont celles du calcul à pas de 2,5 ps, sans amortissement parallèle ajouté.

| Cport et écart | H227 | V1 | V2 |
|---|---:|---:|---:|
| 50 pF et 41,77 ns | 6,166 V | 5,139 V | 5,146 V |
| 300 pF et 44,22 ns | 5,843 V | 6,065 V | 5,918 V |
| 100 pF et 21,71 ns | 5,890 V | 6,004 V | 5,962 V |

Les trois modèles dépassent 5,5 V sur au moins un cas. Le fait que V2 reste sous 6 V sur ces neuf maxima n’autorise pas un changement de condensateurs. Le cas V1 à 300 pF est défavorable face à H227, alors que le cas à 50 pF est favorable. Un gain local d’inductance ne garantit donc pas un gain de tension pour chaque excitation.

### Premier appel depuis une bobine au repos

Une montée de 1,03827 A en 10 ns sous 4,4 V ne correspond pas à la magnétisation initiale d’une bobine de 470 nH. Les essais symétriques constituent une épreuve de commutation du courant de port. Les [270 calculs distincts](Demarrage.csv) imposent une montée de durée L × ΔI / VIN, soit environ 111 ns à 4,4 V et 147 ns à 3,32 V. La tension de sortie et les pertes sont négligées pour fixer cette pente. La commutation coupe ensuite la demande d’entrée en laissant la bobine poursuivre son courant dans une autre branche. La grille de Cport couvre 0, 10, 50, 100, 300 et 500 pF.

| Source et descente | Maximum H227 | Maximum V1 | Maximum V2 |
|---|---:|---:|---:|
| 3,32 V et 5 ns | 5,079 V | 4,957 V | 4,959 V |
| 4,40 V et 5 ns | 6,198 V | 6,052 V | 6,052 V |
| 4,40 V et 10 ns | 5,384 V | 5,306 V | 5,235 V |

La pente réelle et le courant au premier arrêt du transistor restent inconnus. Le pas de 10 ps est insuffisant pour une métrologie précise à 125 ps de descente. L’écart maximal au pas de 20 ps atteint 24,1 mV sur l’ensemble de la grille de démarrage. Aucun seuil firmware ne peut être tiré de ces calculs.

## Contrôle numérique

Le [banc témoin](Paires.cir) laisse le traitement parallèle des inductances à LTspice. Le [second banc](Explicite.cir) spécifie 1 TΩ en parallèle sur chacune des 36 inductances. Les neuf excitations sont rigoureusement identiques. L’écart maximal entre le calcul et LTspice passe de 211,73 à 0,147 mV. Pour le premier point H227, le [témoin](Paires.txt) donne 5,954 V et le [second calcul](Explicite.txt) 6,166 V. Cette différence suffit à changer la position relative à 6 V. La [documentation Analog Devices](https://wiki.analog.com/_media/disablefetchtracking/ltspice_examples.pdf#page=72) décrit une option d’amortissement minimal en l’absence de Rpar. Aucune préférence globale du simulateur n’a été modifiée. La valeur de 1 TΩ permet de comparer au modèle idéal. Elle ne représente pas les pertes physiques.

### Sensibilité numérique sur fronts de 2 et 5 ns

Les [24 mesures initiales](Verification.csv) à 3,32 V, intervalle 80 ns et Cport de 10 ou 100 pF présentent un écart maximal de 2,230 V à la propagation linéaire. Sur le [même circuit avec Rpar explicite](BancR.cir) l’[écart maximal](Amortissement.csv) descend à 141,81 mV, encore trop grand pour classer un cas voisin d’un seuil. Les deux plus grands écarts concernent V1 et V2 à 10 pF avec fronts de 2 ns. Ils restent très au-delà du domaine de tension du composant.

[Rejeu numérique à pas fixe](Pas.csv) par intégration trapézoïdale de la matrice d’état de H248. Les ruptures de pente coïncident avec la grille. Les écarts maximaux à la propagation par exponentielle matricielle sont de 146,67, 35,51, 8,75 et 2,17 mV aux pas de 10, 5, 2,5 et 1,25 ps. À 10 ps, la différence maximale entre le calcul trapézoïdal et LTspice à pas adaptatif plafonné à 10 ps reste inférieure à 4,86 mV. Le circuit linéaire étant peu amorti, l’écart de phase accumulé avant la deuxième commutation affecte les extrema.

Sur les deux circuits les plus sensibles, la [reprise LTspice à 2,5 ps](Fin.txt) réduit l’écart maximal sur les [quatre extrema](Convergence.csv) de 141,81 à 8,762 mV. L’écart au calcul trapézoïdal de même pas reste inférieur à 0,066 mV. Cette vérification justifie de fixer explicitement les pertes et de contrôler la convergence temporelle avant toute interprétation du modèle actif.

## Décision et essais nécessaires

1. Garder H227 intacte. La grille de temps grossière masquait un dépassement dans le modèle idéal. Aucun condensateur, filtre ou écrêteur retenu sur ce seul résultat.
2. Caractériser la fréquence de résonance et les pertes de la banque d’entrée sous polarisation. Obtenir les courants de port, les capacités et les durées de commutation au boîtier. Tenir compte de la capacité de la sonde dans le modèle. Les capacités Cport balayées sont des hypothèses.
3. Sur un futur banc autorisé, relever VIN entre U3.10 et U3.8, courant de L1, enveloppe SYS et PG avec horodatage commun, séparément au premier cycle et en conduction établie, sur batterie et sur charge. Contrôler la bande passante de la chaîne de mesure et les retours de sonde. Aucun essai physique effectué ici.
4. Si les limites absolues sont approchées, garder le blocage et recouper par une seconde méthode de mesure avant de choisir un changement de placement ou un amortissement.

## Reproduction

Utiliser [lecture.sh](lecture.sh) sous environnement jetable à basse priorité. Les cinq journaux correspondent à 24 + 9 + 9 + 24 + 4 mesures. Chaque lanceur vérifie l’empreinte du circuit et conserve le journal existant. Les commandes de calcul relisent les sources H248 et ne changent aucune carte. [CPU principal](ChargeCPU.csv), [lectures](ChargeLecture.csv), [paires](ChargePaires.csv), [amortissement explicite](ChargeExplicite.csv), [second lot](ChargeBancR.csv), [pas fin](ChargeFin.csv). Le journal conserve une lecture prématurée avant la fin de Front et une erreur de nom de fichier dans le rejeu trapézoïdal. Les deux contrôles ont ensuite abouti.
