# H229 · Interaction radio et acquittement caméra

**Ne pas utiliser la suspension radio comme garantie DOVDD.** Le [banc LTspice](Pause.cir) donne [2,703815 V](Pause.txt) au minimum quand la radio passe de 355 à 95 mA pendant les échanges SCCB. Il manque 1,185 mV à la garde interne de 2,705 V. Il reste 3,815 mV au-dessus du seuil projet de 2,700 V. Aucun essai physique.

Les [dix calculs RC](Synthese.csv) reprennent H221 à deux pas de temps, avec émission continue, sans émission et pour trois interruptions débordant de 0, 250 ou 1 000 ns de chaque côté des commandes. Les rampes imposées durent 100 ns. Les trois interruptions donnent la même garde minimale à 1 µV près, −1 186 µV. En émission continue elle est de −1 057 µV. Les trois minima LTspice, global, court et long, diffèrent du modèle RC à débordement nul de moins de 1,24 µV.

## Pourquoi le signe change

Avec une cellule à vide de 3,70 V et 140 mΩ, les [retours de masse](Contributions.csv) pendant l’acquittement contribuent à hauteur de +3 599, −3 246 et −223 µV pour le pack, le convertisseur et le WROOM. Le solde est de +130 µV sur IO à source AL1 imposée, alors que SYS perd 128 mV. Une variation de 130 µV de cette source suffirait à annuler le gain. Le rapport indiqué est un seuil statique, aucune réjection du PMIC n’est démontrée.

Les hypothèses sont celles de [H221](../221-commutation/README.md) avec XCLK à 24 MHz, 30 pF externes, demi-capacité, 175 mΩ pour U151 et 20 mΩ par branche de nappe à 25 °C. Le modèle interpole les courants de pack et du convertisseur entre équilibres. Les réponses internes du convertisseur et de l’AXP, le déphasage des courants et la faisabilité du pilotage radio restent à mesurer. Les matrices de puissance de H164 restent applicables à [H227](../227-sda/README.md).

Sous jetable.py à priorité basse, exécuter successivement `bash suite.sh`, `python3 cpu.py banc python3 banc.py`, `python3 ../174-horloge/lancer.py Pause`, `python3 cpu.py retour python3 retour.py` et `python3 cpu.py verifier python3 verifier.py`. Le lanceur réutilise le journal si son empreinte correspond. La première lecture de la matrice grossière a échoué sur un chemin relatif corrigé dans retour.py. [Journal CPU](ChargeCPU.csv), [affinité](Affinite.csv), [AMDEC](AMDEC.csv).
