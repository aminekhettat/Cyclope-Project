# H234 · Courant USB dans la monocarte H227

**Le seuil de 148 mA de H232 reste un repère de calcul.** Le partage des retours par J1 change le courant local. Les trois vias VBUS restent en série et voient le courant entier. À 320 mA de charge demandée, même la charge seule dépasse le filtre interne VBUS de 33,4 mA. Conserver les protections et les règles. Aucun réglage de charge validé.

## Résultats à chaud

Courants efficaces sur 200 ms, en mA. Modèle J de H232, cuivre à 70 °C, batterie à 3,70 V et 140 mΩ, source de 5 V supposée autoriser 1 A. Les deux contacts de chaque polarité sont équivalents à 50 mΩ chacun dans le cas de base. La crête simultanée dure 100 µs.

| Passage physique | Charge seule | Charge active | Crête en activité |
|---|---:|---:|---:|
| Trois vias VBUS, chacun | 321,45 | 424,02 | 888,94 |
| A1+B12 vers S1 à x = 119,32 mm | 159,08 | 209,85 | 439,97 |
| A12+B1 vers S1 à x = 110,68 mm | 162,36 | 214,17 | 448,97 |
| Via de masse (112,25, 68,45), F vers In1 | 1,42 | 1,42 | 1,42 |

L’[empreinte](Empreinte.csv) comporte quatre pastilles distinctes pour huit numéros. Le calcul à injection unique donne 1 A dans le via de masse pour 1 A de retour injecté. Avec [les autres courants simultanés](Commun.csv), notamment celui du pack en charge, les contributions signées se compensent presque entièrement dans ce segment. Les deux trous métallisés S1 assurent le passage vers B.Cu dans le modèle. Vérifier leur métallisation, la liaison au cuivre et les joints après vibration. Le modèle ignore la conduction éventuelle par la coque métallique du connecteur.

Sur l’aller, les deux pastilles portent 184,73 et 239,29 mA efficaces en activité. Les pertes moyennes atteignent 9,06 mW dans les contacts, 6,69 mW sur USB5 et 1,25 mW dans la masse commune avec tous les retours. Si un retour s’ouvre, l’autre porte les 424,02 mA. Le minimum de tension calculé à U1.37 sur toute la matrice vaut 4,641 V. Ce résultat suppose une source idéale en amont du câble. Il ne couvre ni les creux transitoires ni le démarrage.

## Décision de dimensionnement

| Filtre H232 à +10 K | Courant efficace du filtre | Consigne au croisement en activité | En charge seule |
|---|---:|---:|---:|
| GND prise, injection unique | 264 mA | 147,61 mA | 262,55 mA |
| VBUS | 288 mA | 174,48 mA | 286,55 mA |
| USB5 | 312 mA | 200,83 mA | 310,55 mA |

Ces [croisements](Seuils.csv) isolent un critère à la fois, sans réserve. Le partage de J1 ne justifie ni de relever la consigne ni de supprimer un via. Les trois vias VBUS en (116,05, 65,50), (101,50, 72,45) et (105,60, 68,30) conduisent chacun 100 % du courant sur les trois intervalles de couche, pour les deux procédés. Le filtre VBUS porte sur la section critique du réseau. Il ne mesure pas la température des vias. Exiger les sections finies minimales, puis mesurer courant efficace et température dans la coque, y compris au branchement avant firmware et pendant la reprise de charge. [AMDEC](AMDEC.csv).

## Vérification et reproduction

Les [hypothèses H232](../232-courant/README.md) restent applicables. Quatre extractions sur copie ajoutent des ports par numéro. La résolution impose la même tension de source sur les branches raccordées et contrôle courant et puissance. Les courants imposés restent ceux de H232. La résistance série hors contacts et cuivre vaut 190 mΩ, câble et U2 inclus. Les résistances par pastille de 50, 150 mΩ et le circuit ouvert sont des hypothèses de sensibilité. Les cinq répartitions de chaque polarité sont croisées pour J et P, deux modes de charge et deux budgets USB supposés de 0,5 et 1 A. Les [200 cas](Repartition.csv) couvrent [500 phases](Phases.csv). Les différences de tension ne rétroagissent pas sur le modèle AXP. Le partage réel, les étranglements plans et les températures restent à vérifier.

Dans un répertoire jetable avec les dépendances H232, lancer depuis ce dossier à priorité basse, sous surveillance [CPU](ChargeCPU.csv).

```bash
bash suite.sh
python3 cpu.py partage python3 partage.py
python3 cpu.py seuils python3 limites.py
python3 cpu.py commun python3 commun.py
```
