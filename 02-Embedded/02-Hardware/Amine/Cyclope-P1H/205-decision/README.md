# H205 · Bilan de décision sur la distribution caméra

**Conserver [H164 Renfort](../164-diodes/Renfort/Cyclope.kicad_pro) comme référence de travail. Ne pas fabriquer ni alimenter.** H205 est une revue des copies. Elle ne modifie aucun schéma, composant ou routage.

| Question | Décision et preuve |
|---|---|
| Le renfort AL1 suffit-il ? | [LTspice H179](../179-diagonale/Transitoires.csv) donne 2,704932 V au minimum et 2,705078 V en moyenne finale. La garde de 2,705 V manque de 68 µV au minimum. Les onze résultats de [H184](../184-fronts/RC-179-0.125-1.0.csv) diffèrent de moins de 0,94 µV. Cette concordance vérifie le calcul, pas les hypothèses du capteur. [H182](../187-bilan/README.md) réduit encore AL1, au prix d’une résistance V33 supérieure vers le WROOM. |
| Peut-on compter sur une masse commune dans la caméra ? | [H204](../204-masses/README.md) donne des marges de −384 à +503 µV selon la liaison interne et J2.23. Obtenir le plan du module, le sens de nappe et les cinq résistances de branche. |
| Faut-il renforcer DVDD ? | [H203](../203-revue/README.md) conserve le cuivre existant. Les variantes H198 et H201 améliorent la chute mais aggravent certains défauts internes. La résistance de piste ne peut pas protéger le cœur. |
| La séquence est-elle sûre ? | [H197](../197-revue/README.md) documente la chronologie et les limites du repli logiciel. Les ADC amont peuvent annoncer une tension correcte avec un interrupteur ouvert. L’arrêt par logiciel seul ne maîtrise pas un défaut traversant de U153. |
| Le PCB est-il prêt ? | Quatre couches, 1 mm, 166 implantations et [318 vias contre 319](../187-bilan/Vias.csv). H179 et H201 ont zéro connexion restante, zéro erreur ERC et de parité et zéro écart expérimental. Les 106 écarts de référence subsistent. La masse haute de 55,561 g dépasse la limite de 5,561 g. Les [réserves système](../173-decision/README.md) restent applicables, notamment thermique, ESD, autonomie, batterie basse, USB et stabilité du convertisseur. |

## Conditions de reprise

1. Décider comment confirmer les trois tensions en aval. Étudier en priorité un superviseur indépendant sur copie si autorisé. Conserver les ADC amont. Définir avec le fournisseur le critère tension-durée pour la perte de régulation et la liaison interne entrée-sortie de U153.
2. Après arbitrage, simuler les défauts et la chronologie sur la même grille, puis vérifier les extrêmes entre points, dont les [intervalles H201](../201-partiel/Intervalles.csv). Ne transférer aucun changement sans relecture KiCad et contrôle des effets sur le reste de la carte.
3. Le calcul Masse H175 a fourni [118 instants](../175-nappe/Traces.csv) mais son journal ne se termine pas. Ne pas relancer en double. Garder les journaux CPU et affinité actifs dans le dossier H175 jusqu’à la fin du processus ou à l’autorisation d’arrêt ciblé.

Le [registre AMDEC](Registre.csv) consolide 190 observations historiques ouvertes dont 102 en F3. Il inclut des scénarios qui se recoupent entre variantes. Le [contrôle](audit.py) vérifie les liens de H179 à H204, les originaux, l’empreinte LTspice, les onze comparaisons H179 et les contrôles de H203. Pour reproduire sous jetable.py à priorité basse, utiliser `python3 cpu.py audit python3 audit.py` puis `python3 cpu.py registre python3 registre.py`. [Journal CPU](ChargeCPU.csv).
