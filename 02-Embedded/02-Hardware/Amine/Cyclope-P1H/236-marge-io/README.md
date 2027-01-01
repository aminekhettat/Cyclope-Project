# H236 · Budget de tension à la caméra

**Aucune garantie de 2,705 V à l’entrée IO sur H227.** Les calculs RC à 24 MHz rejouent les contacts et les signaux de [H229](../229-coincidence/README.md) avec les matrices à section réduite de [H232](../232-courant/README.md). La limite de 2,705 V inclut une garde interne de 5 mV. Les valeurs suivantes ne sont pas des mesures. Les deux bancs LTspice ont été préparés pour vérification indépendante. Le premier calcul était encore actif lors de ce bilan.

| Hypothèse à 70 °C | Marge IO sans TX | Marge IO en TX | Marge logique sans TX | IO sans TX avec interrupteur idéal |
|---|---:|---:|---:|---:|
| Cuivre historique | −1,186 mV | −1,057 mV | +1,617 mV | Non recalculée |
| J | −4,223 mV | −4,003 mV | −1,190 mV | −0,107 mV |
| P | −1,877 mV | −1,776 mV | +1,161 mV | +2,240 mV |

Le [bilan continu](Chutes.csv) à 3,70 V et 140 mΩ, sans TX et avec acquittement, impose 23,60 mA sur AL1. En J, la piste AL1 perd 5,82 mV, U151 4,13 mV, la piste DOVDD 1,75 mV, la masse commune 0,70 mV et la nappe 2,53 mV dont 2,23 mV au retour. Ces contributions dépassent déjà les 11 mV disponibles en partant de 2,716 V. La [simulation RC](Essais.csv) ajoute les fronts et le demi-découplage. La limite sans TX à 2,700 V ne garde que 0,777 mV avant dispersion supplémentaire du régulateur, du câblage et des contacts. Le point haut de H232 emploie d’autres courants. Ne pas additionner ces résultats.

Les [croisements à 1 mΩ près](Seuils.csv) montrent, avec 20 mΩ par branche à 25 °C, un budget total AL1 et U151 de 242 à 243 mΩ pour J et de 244 à 245 mΩ pour P. La piste seule atteint 246,65 mΩ dans J. À 10 mΩ par branche, la borne basse du budget de U151 remonte à 48,35 mΩ dans J et 148,21 mΩ dans P. Les seuils ne laissent aucune réserve. Une charge idéale de 0 mΩ est un test de sensibilité. Conserver les protections et l’isolation tant que les résistances de la nappe et de U151 au point réel ne sont pas garanties.

## Reproduction

Sous jetable.py à priorité basse, utiliser `python3 cpu.py bilan python3 marge.py`, puis `python3 cpu.py seuils python3 seuils.py` et `python3 cpu.py banc python3 banc.py`. Le premier essai s’est arrêté sur la garde logique de H174. Le solveur point.py restitue sa valeur négative et contrôle l’équilibre, la marge SYS, le WROOM et l’entrée de l’ALDO. Les quatre points de référence reproduisent les états H174 et les minima dynamiques H229. Les pas de 1/12 et 1/24 ns concordent à moins de 1 µV. Les hypothèses de résistance de U151 restent celles de [H221](../221-commutation/README.md).

[Capture J](CaptureJ.cir) et [Capture P](CaptureP.cir) représentent le cas sans TX à 175 mΩ et 20 mΩ par branche. Les températures sont intégrées aux résistances. Le modèle ne simule ni la régulation interne de l’AXP ni les transitoires inductifs. Le lot `python3 ../174-horloge/lancer.py CaptureJ CaptureP` est à exécuter une seule fois. Vérifier la fin et les empreintes des journaux avant `python3 cpu.py verification python3 verifier.py`. Aucune validation LTspice revendiquée sans ces journaux.
