# H266 · Bilan d’énergie du témoin Direct

**Réserve H271.** Le banc utilise une liaison U3 vers U4 de 176,04 mΩ en J. La [correction du trajet de masse](../271-banc/README.md) donne 114,76 mΩ. Conserver ces résultats comme témoins historiques.

**Conserver les hypothèses prudentes de dimensionnement.** De 650 à 700 µs, les deux charges reçoivent 91,26 % de l’énergie fournie par la source simulée de 3,32 V. Ce résultat porte sur un seul palier et exclut le pack, le chargeur et les alimentations de la caméra en amont de U3. Le [témoin Direct](../250-temoin-u3/Direct.cir) omet les inductances de découplage locales. Aucun gain d’autonomie garanti.

## Bilan aux bornes des charges

| Intervalle en µs | Source en µJ | Charges en µJ | Variation des réserves en µJ | Pertes externes calculées en µJ | Résidu en µJ |
|---|---:|---:|---:|---:|---:|
| 650 à 700 | 84,788 | 77,380 | −0,072 | 4,794 | 2,687 |
| 600 à 700 | 169,184 | 154,682 | −0,512 | 9,591 | 5,422 |
| 550 à 700 | 180,264 | 185,442 | −21,117 | 10,099 | 5,840 |

Lire chaque ligne indépendamment. Le [bilan](Bilan.csv) décompose l’énergie source en somme des quatre termes suivants. Une variation négative correspond à une restitution d’énergie. Le résidu comprend les pertes du modèle de convertisseur et toute contribution non résolue, y compris les simplifications du modèle et de l’interpolation. Il ne permet pas de calculer directement la température de jonction. Sur la plus longue fenêtre, le rapport brut de 102,87 % provient de la décharge des condensateurs. Écarter cette fenêtre pour toute extrapolation de rendement.

Le [détail](Port.csv) de 650 à 700 µs attribue 2,477 µJ aux 189,56 mΩ de source et de liaison amont, 1,067 µJ à L1 et aux pistes LX, 1,109 µJ à la liaison WROOM. Les résistances série des onze condensateurs représentent ensemble 0,139 µJ. Le rapport de 95,17 % entre les énergies reconstituées aux bornes de conversion inclut L1. Il dépend des états de début et fin. Le chiffre de 91,26 % à la charge comprend également les deux liaisons et les pertes des banques. Ces deux définitions ne sont pas interchangeables.

## Relâchement du courant

La [lecture](Descente.csv) des fenêtres closes jusqu’à 799 µs montre la chute de charge de 475 à 195 mA de 700,1 à 700,2 µs. Au port WROOM, le maximum de cette fenêtre vaut 3,29004 V à 702,386 µs. L’interpolation utilise les points de la trace et les bornes exactes de chaque intervalle. Le [journal complet](../250-temoin-u3/Direct.txt) confirme ce maximum jusqu’à 800 µs. Les autres variantes et la stabilité restent à qualifier.

## Méthode et contrôles

Le [calcul](bilan.py) part des traces de H254 à partir de 500 µs. Il reconstitue les tensions internes des onze capacités avec ESR et le courant de la liaison inductive par résolution exacte à excitation linéaire entre les points LTspice. Les trois énergies magnétiques et les onze énergies électriques sont évaluées en début et fin d’intervalle. Les puissances et pertes utilisent les produits intégrés d’interpolants linéaires. Les premiers 50 µs servent à dissiper l’influence de l’initialisation des états reconstruits.

Le [contrôle](verifier.py) rapproche trois fenêtres des bilans de [L1](../254-bobine/Pertes.csv), de [la source](../255-source/Energie.csv) et de [la liaison radio](../259-liaison/Charge.csv). Le [doublement des subdivisions](Precision.csv) modifie chaque terme de moins de 5 pJ. Cette précision numérique ne tient pas compte des erreurs du modèle, des pas d’enregistrement ou des dispersions des composants. Les rapports sont réservés aux fenêtres de forte charge.

Rejouer les deux premières commandes sous environnement jetable et priorité basse. La dernière suppose la trace transitoire encore accessible avec son circuit homonyme. [CPU du bilan](ChargeCPU.csv) et [CPU de la lecture](ChargeLecture.csv).

```bash
python3 cpu.py bilan python3 bilan.py
python3 cpu.py verification python3 verifier.py
python3 lecture.py relachement python3 relachement.py /chemin/vers/Direct.raw
```
