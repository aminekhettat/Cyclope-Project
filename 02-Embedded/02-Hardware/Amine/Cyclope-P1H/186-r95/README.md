# H186 · Faut-il augmenter R95 ?

**Conserver R95 à 1 kΩ.** Une résistance de 10 kΩ ferait passer 144 points continus sur 144 à 40 mΩ, mais son pire cas ne laisse que 21 µV. En reprenant ce point sur les fronts, le déficit atteint 198 µV avec le découplage nominal. La décharge de l’horloge deviendrait aussi plus lente. Aucun remplacement n’est implanté.

## Consommation, achat et marge

Le [calcul continu](grille.py) repart de H182. Le rapport cyclique vaut 50 %, la tension haute 2,8 V et la résistance est prise à −1 %. Les [références 0402](../154-chgled/BOM.csv) sont déjà employées sur la carte. Ni le nombre de pièces, ni le nombre de références ne diminuent. Le premier contrôle de nomenclature a révélé que R34 et R40 emploient également C11702 sous une autre notation de valeur. Le script contrôle les codes. Stock et prix du lot à reconfirmer.

| R95 | Code | Courant moyen en mA | Perte en mW | Cas à 40 mΩ sur 144 | Garde minimale en mV |
|---|---|---:|---:|---:|---:|
| 1 kΩ | C11702 | 1,414 | 3,96 | 115 | −0,431 |
| 2,2 kΩ | C25879 | 0,643 | 1,80 | 139 | −0,157 |
| 4,7 kΩ | C25900 | 0,301 | 0,84 | 143 | −0,036 |
| 10 kΩ | C25744 | 0,141 | 0,40 | 144 | +0,021 |

[Bilan](Bilan.csv) et [576 points](Cas.csv). Aucun passage à 80 mΩ. La puissance économisée ne s’applique que lorsque XCLK commute. Elle ne permet pas de déduire une autonomie sans le cycle d’utilisation et les autres charges.

## Arrêt asynchrone

La [fiche Nexperia du 74LVC1G08, tableau 7](https://assets.nexperia.com/documents/data-sheet/74LVC1G08.pdf#page=5) indique ±2 µA pour IOFF à alimentation nulle et entrée ou sortie à 5,5 V. Cette condition ne borne pas la fuite totale de la nappe et de la caméra pendant la chute du rail. Le [balayage](Arret.csv) suppose la sortie libérée et injecte le courant côté caméra. Pour une fuite totale imposée de 20 µA, 30 pF et R32 de 22 Ω, la descente depuis 2,884 V vers le repère comparatif de 300 mV prend 72 ns à 1 kΩ et 1,006 µs à 10 kΩ. À 50 µA, 10 kΩ ne permet plus d’atteindre ce repère. Ce seuil est une hypothèse de comparaison. Le [banc LTspice H95](../95-video/README.md) étudie séparément le passage à 540 mV.

Prévoir RUN bas pendant que la porte est encore alimentée et vérifier la perte brutale de DOVDD. Le rappel ne garantit pas la suppression du dernier front. Ne pas supprimer R95.

## Fronts de courant

Le [banc](point.py) adapte [H184](../184-fronts/README.md) à XCLK et PCLK de 24 MHz, 30 pF externes, activité vidéo de 0,5, radio au repos et acquittement. Le pas est de 1/12 ns. La forme des impulsions de charge reste une hypothèse. La composante active du courant est étalée sur 3 ns équivalentes. Les transitions vidéo restent modélisées en moyenne.

| R95 | Boucle à 25 °C | Découplage | Écart minimal à la garde |
|---|---:|---:|---:|
| [1 kΩ](Front-1000-50-40.csv) | 40 mΩ | 50 % | −781 µV |
| [2,2 kΩ](Front-2200-50-40.csv) | 40 mΩ | 50 % | −522 µV |
| [4,7 kΩ](Front-4700-50-40.csv) | 40 mΩ | 50 % | −407 µV |
| [10 kΩ](Front-10000-50-40.csv) | 40 mΩ | 50 % | −354 µV |
| [10 kΩ](Front-10000-100-40.csv) | 40 mΩ | 100 % | −198 µV |
| [1 kΩ](Front-1000-50-30.csv) | 30 mΩ | 50 % | −150 µV |
| [4,7 kΩ](Front-4700-50-30.csv) | 30 mΩ | 50 % | +224 µV |

Le dernier point ne suffit pas à valider un changement de rappel ou la résistance de nappe. Vérifier la répartition des retours [H175](../175-nappe/README.md) et les limites de fonctionnement de la caméra avant tout arbitrage. Depuis ce dossier sous jetable.py à priorité basse, utiliser `bash suite.sh`. Le modèle H184 accepte désormais une période paramétrée, conservée à 50 ns par défaut. [AMDEC](AMDEC.csv) et [journal CPU](ChargeCPU.csv).
