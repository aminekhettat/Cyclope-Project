# H219 · Transitoires avec cuivre interne de 35 µm

**Le résultat dépend du retour de la nappe.** Pour une boucle totale de 40 mΩ à 25 °C, le minimum différentiel dépasse la garde IO lorsque les deux branches valent 20 mΩ. Il manque 809 µV si le retour seul vaut 30 mΩ dans le cas extrême étudié. Ces essais ne justifient pas un changement d’empilage.

## Deux calculs à 20 MHz

Le [générateur](generer.py) utilise les matrices [H217](../217-epaisseur/README.md) et les charges H174. Le [journal LTspice](Bus219.txt) confirme un minimum de 2,706150 V dans le [banc SCCB à courant d’horloge moyen](Bus219.cir). Le calcul dure 35 µs simulées.

Le [calcul RC](fronts.py) reprend les fronts par la méthode de [H184](../184-fronts/README.md). Il donne un minimum de [2,706008 V](Pas-0.125-1.0.csv) avec découplage nominal et de [2,705916 V](Pas-0.125-0.5.csv) avec la moitié des capacités de découplage. Les deux pas de 0,125 et 0,0625 ns donnent des minima concordant à moins de 0,001 µV. Seul le banc à courant moyen a été exécuté sous LTspice ici.

## Point H217 le plus faible à 40 mΩ

Le [rejeu](extreme.py) retient XCLK et PCLK de 24 MHz, 30 pF externes, activité de 0,5, acquittement distant, WROOM à 95 mA et masses du module séparées. La dernière colonne compare le minimum au seuil de projet de 2,705 V.

| Aller / retour à 25 °C | Découplage | Garde continue | Garde sur les fronts |
|---|---:|---:|---:|
| [20 / 20 mΩ](Extreme-20-20-1-0.0833333.csv) | 100 % | +494 µV | +291 µV |
| [20 / 20 mΩ](Extreme-20-20-0.5-0.0833333.csv) | 50 % | +494 µV | +153 µV |
| [10 / 30 mΩ](Extreme-10-30-0.5-0.0833333.csv) | 50 % | −469 µV | −809 µV |
| [30 / 10 mΩ](Extreme-30-10-0.5-0.0833333.csv) | 50 % | +1 457 µV | +1 115 µV |

La [division du pas par deux](Extreme-20-20-0.5-0.0416667.csv) sur le cas symétrique à 50 % confirme le minimum à moins de 0,001 µV. L’incertitude physique n’est pas bornée par cet écart numérique. Vérifier les contacts, l’impédance du module et les [défauts du cœur](../220-defaut/README.md).

Sous jetable.py à priorité basse, utiliser `bash suite.sh`, `bash ltspice.sh` et `bash extreme.sh`. Le lanceur conserve le journal LTspice si l’empreinte correspond. Le [journal CPU](ChargeCPU.csv) inclut une première erreur de chemin corrigée avant génération. [Affinité](Affinite.csv) et [AMDEC](AMDEC.csv).
