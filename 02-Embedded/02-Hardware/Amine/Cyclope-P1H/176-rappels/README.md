# H176 · Arbitrage entre rappels SCCB, temps de montée et tension IO

**Garder R24 et R25 à 1,5 kΩ pour le témoin. Aucun couple de rappels identiques ne couvre toute la grille explorée.** Ne pas modifier le schéma tant que la capacité installée et les résistances de trajet ne sont pas bornées. Le bus de l’AXP, les rappels de RESETB et PWDN et la résistance de décharge de l’horloge ne changent pas.

## Comparaison

Le [calcul](comparer.py) reprend les [essais LTspice H85](../85-ov3660/od.csv) des deux lignes et recalcule les 48 points d’acquittement de [H174](../174-horloge/README.md) pour chaque résistance. Le courant de SDA est repris côté module, celui de SCL côté WROOM. Le filtre de temps est le critère interne prudent 10 à 90 % en 300 ns de H85. Il ne garantit pas les temps d’établissement et de maintien. La tension retenue est 2,705 V au minimum après chute dans les deux branches de même résistance. Les courants maximaux par ligne supposent 2,884 V et −1 % sur R. Les calculs de chute utilisent le coin bas commun à H174.

| R24 et R25 | Code présent sur H164 | Courant par ligne | Montée à 75 pF | Cas sur 48 passant les deux critères à 40 mΩ, pour 35 / 75 / 120 pF |
|---|---|---:|---:|---:|
| 1 kΩ | C11702 | 2,91 mA | 167 ns | 0 / 0 / 0 |
| 1,5 kΩ | C25867 | 1,94 mA | 250 ns | 7 / 7 / 0 |
| 2,2 kΩ | C25879 | 1,32 mA | 367 ns | 33 / 0 / 0 |
| 3,3 kΩ | aucun identifié | 0,88 mA | 552 ns | 46 / 0 / 0 |

[Résultats détaillés](Arbitrage.csv). Rien ne passe à 80 mΩ. La présence d’un code en [BOM](../154-chgled/BOM.csv) ne donne pas une garantie de stock. Aucun changement de composant retenu. [Courants et marges](Courants.csv) au cycle moyen, sans les creux pulsés de H174.

## Pourquoi une autre valeur ne suffit pas

Le [balayage continu](Seuils.csv) calcule la résistance minimale pour satisfaire la chute IO à 40 mΩ puis la capacité maximale compatible avec le filtre de montée. La recherche est bornée entre 900 Ω et 100 MΩ. Une case vide indique que même 100 MΩ ne passe pas le filtre de tension, sans suggérer l’emploi d’une telle résistance. Pour la montée RC à +1 % et fuite entrante vers la masse de 1 µA, la tension finale est 2,716 V moins le produit de R par la fuite. Le temps est RC multiplié par le logarithme du rapport des écarts de cette tension aux niveaux 10 et 90 %. L’écart aux douze cas LTspice de H85 est inférieur à 3 ns.

- À 20/10 MHz et 15 pF sur MCLK, activité 0,5 et émission, il faut au moins 1 538 Ω pour tenir la garde. À 75 pF sur le bus, la montée impose au plus 1 798 Ω. Cette fenêtre étroite ne couvre pas les autres activités ni les incertitudes de la charge.
- À 24/24 MHz, 30 pF sur MCLK, activité 0,5 sans émission, il faudrait au moins 4 226 Ω. Même à 35 pF de bus, le plafond est de 3 840 Ω. La capacité de bus devrait tomber sous 31,8 pF dans ce cas. Le courant de retour partagé explique que la marge différentielle ne soit pas monotone avec la consommation radio.
- À 80 mΩ, le bus au repos échoue déjà dans [H174](../174-horloge/Grille.csv). Réduire le courant des seuls rappels ne permet pas de compenser le trajet.

## Essai à privilégier

Mesurer séparément la capacité réelle de SCL et SDA, la tension basse pendant ACK, le courant de puits et les deux résistances aller et retour indiquées dans [H175](../175-nappe/README.md). Utiliser 20/10 MHz comme témoin. Mesurer lors d’un échange avant acquisition puis sous trame. Une séparation logicielle exige de vérifier les transactions indispensables pendant la vidéo et les arrêts d’urgence. Aucun changement de cadence ni de seuil autorisé sur ce seul calcul.

Rejouer sous jetable.py à priorité basse avec `python3 cpu.py seuils python3 comparer.py`. Les contrôles reprennent les simulations archivées et ne relancent pas LTspice. [AMDEC ouverte](AMDEC.csv) et [journal CPU](ChargeCPU.csv). Le dernier intervalle de 7 ms du calcul s’est terminé à 100 % global après une admission à charge contrôlée. Le calcul était déjà terminé au relevé.
