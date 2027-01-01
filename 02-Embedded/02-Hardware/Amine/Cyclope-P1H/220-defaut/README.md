# H220 · Défaillance du régulateur du cœur avec 35 µm internes

**Conserver H164 avec 18 µm internes en référence.** L’option [H217](../217-epaisseur/README.md) améliore la chute de tension en fonctionnement. Elle augmente aussi le transfert de charge de C155 vers le module en cas de défaut interne de U153.

Le [calcul de ports](extraire.py) repart de H164 avec les épaisseurs de H217. Les deux maillages couvrent VIN_D, DVDD et le retour GND. L’écart maximal sur les coefficients de boucle à chaud est de 0,098 mΩ. Le [solveur H194](../194-reservoir/charge.py) reprend les mêmes 324 cas, source instantanément ouverte et tension initiale uniforme. La plus forte différence de pic entre les maillages vaut 1,73 µV.

Sur les 54 cas à 1,50 V initial et charge nominale de 80 mA, 20 dépassent 1,575 V contre 18 pour le cuivre initial. Le [comparatif](Defaut.csv) identifie deux franchissements supplémentaires, tous deux pour une entrée initiale à 2,89 V.

| C155 | Capacité module | Défaut | 18 µm | 35 µm |
|---|---:|---:|---:|---:|
| 0,47 µF | 4,7 µF | 1 Ω | 1,57363 V | 1,57639 V |
| 1 µF | 0,1 µF | 10 Ω | 1,57232 V | 1,57733 V |

Sur les [324 cas](Module.csv), la hausse du pic atteint 7,66 mV et le premier franchissement commun aux deux options peut avancer de 417 ns. Pour les 20 cas à 80 mA en dépassement, la tension est déjà redescendue sous le seuil à 250 µs. Une surveillance logicielle à ce délai ne suffit pas à exclure le pic. La limite de fonctionnement et la tenue absolue sont distinctes. Les limites de [H193](../193-transfert/README.md) et les réserves sur la précharge de [H202](../202-precharge/README.md) restent applicables.

Sous jetable.py à priorité basse, utiliser `bash suite.sh` puis `python3 cpu.py comparaison python3 comparer.py`. [Journal CPU](ChargeCPU.csv) et [AMDEC](AMDEC.csv).
