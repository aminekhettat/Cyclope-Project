# H194 · Tension du cœur au module pendant le transfert de charge

Le [calcul H193](../193-transfert/README.md) concentrait tous les condensateurs de sortie au même point. Ici les tensions de C156, C18 et du module évoluent séparément. La panne postulée reste une résistance fixe entre les bornes 1 et 5 de U153. La source amont disparaît instantanément au début du défaut. Ce retrait idéal ne décrit pas la réaction de l’AXP.

## Du PCB au modèle

L’[extraction](extraire.py) recharge et remplit une copie temporaire de [H182](../182-couloir/Couloir/Cyclope.kicad_pcb). Elle résout le cuivre sur les quatre couches à 20 °C. Les matrices sont en mΩ. La diagonale correspond à 1 A entre les deux bornes indiquées. Les autres colonnes décrivent la réponse aux courants des autres branches. Le script contrôle le résidu, la réciprocité et la positivité des matrices.

| Trajet | Maillage de comparaison | Maillage fin |
|---|---|---|
| C155.1 vers U153.1 | [40 µm](VIN_D-0.04.csv) | [20 µm](VIN_D-0.02.csv) |
| U153.5 vers C156.1, C18.1 et J2.15 | [40 µm](DVDD-0.04.csv) | [20 µm](DVDD-0.02.csv) |
| C156.2, C18.2 et J2.10 vers C155.2 | [200 µm](GND-0.20.csv) | [140 µm](GND-0.14.csv) |

La résistance de transfert de 145,36 mΩ entre les trajets C18 et J2 est déjà contenue dans la matrice DVDD. Les deux valeurs propres aux trajets sont 177,31 et 157,12 mΩ. Les additionner en série surévaluerait la chute. La branche de C156 est distincte, à 3,51 mΩ. La résistance commune en entrée vaut 0,612 mΩ et porte la somme des trois courants.

Le [solveur](charge.py) corrige les résistances PCB à 70 °C et ajoute 40 mΩ de nappe et connecteur à 25 °C sur la seule branche du module, corrigés par le facteur 1,17685. Les autres retours du module sont supposés inactifs. La tension de chaque capacité est différentielle. Les tensions proviennent de la décomposition du système linéaire en modes exponentiels. Le code recoupe un sous-ensemble par exponentielle matricielle directe et contrôle la conservation de charge sans consommation.

## Résultats au module

Les [324 cas](Module.csv) croisent trois tensions de C155, deux tensions initiales du cœur, deux capacités effectives de C155, trois capacités de module de 0,1 à 4,7 µF, trois résistances de défaut et trois charges. Les charges de 1 et 80 mA à 1,5 V sont des résistances fixes de 1 500 et 18,75 Ω. La charge réelle hors plage n’est pas connue. Les deux maillages diffèrent de 0,153 mΩ au plus sur les coefficients de boucle à chaud et de 3,74 µV au plus sur les pics calculés.

| Départ à 1,5 V | Cas | Pic supérieur à 1,575 V | Dont déjà sous 1,575 V à 250 µs |
|---|---:|---:|---:|
| Sans consommation | 54 | 54 | 0 |
| Charge nominale de 1 mA | 54 | 53 | 5 |
| Charge nominale de 80 mA | 54 | 18 | 18 |

Sur les 162 départs à 0 V, aucun dépassement de 1,575 V. Cette grille conserve 1,1 µF de sortie sur carte et au moins 0,1 µF sur module. Elle ne contient pas les cas de capacité de sortie totale à 0,55 µF de H193. Une alimentation prématurée reste à traiter même sous 1,575 V.

Avec 1 µF à 2,89 V en entrée, 1 µF sur module, 10 Ω de défaut, cœur à 1,5 V et consommation nulle, le franchissement passe de 1,24 µs en H193 à 1,37 µs ici. À 80 mA nominaux, le pic se limite à 1,547 V pour 10 Ω mais atteint 1,837 V pour 1 Ω. Dans ce dernier cas la tension tombe à 27,5 mV à 250 µs. Une lecture tardive peut donc bien détecter une sous-tension tout en ignorant la surtension antérieure.

Ces résultats ne couvrent pas les inductances, l’ESR, les limites internes, les injections ni les protections de la caméra. Le pas de lecture logiciel ne peut pas être crédité comme protection contre ces excursions. Voir les [limites de tension H193](../193-transfert/README.md) et l’[AMDEC](AMDEC.csv).

Depuis ce dossier, sous jetable.py à priorité basse, utiliser `bash suite.sh`. Le [journal](ChargeCPU.csv) conserve l’erreur de conversion du résidu corrigée avant les six extractions. Le calcul local a été suspendu à 78,70 % et repris après vérification de la marge.
