# H269 · Tension nécessaire au superviseur pendant une phase établie

**Le contrôle de tension du WROOM seul ne suffit pas.** Le [MAX811T, page 2](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX811-MAX812.pdf#page=2) peut retenir le reset jusqu’à 3,15 V entre U81.4 et U81.1. En imposant 3,094 V à la sortie du convertisseur comme dans H232, même la phase émission seule admise par H232 en J chaud donne seulement 3,08751 V au superviseur. Cette hypothèse ne garantit donc pas la libération de ESP_EN. Elle n’établit pas non plus qu’un exemplaire réel va redémarrer.

## Résultat de l’extraction sur H227

[H232](../232-courant/README.md) fournit les courants de chaque phase, sans modifier la puissance demandée quand la tension d’observation change. Le [tableau complet](Supervision.csv) contient 1 360 observations, avec les échecs initiaux préservés. U56 et U301 sont observés sans assimiler leurs entrées au seuil de U81. Les [maxima par profil](Mesure.csv) imposent simultanément 3 V au WROOM et 3,15 V à U81. Ces frontières sans réserve sont exprimées aux bornes U3.6 et U3.8.

| Phase J à 70 °C, batterie à 3,7 V | Chute différentielle U81 | Minimum à U3 | Autres filtres H232 |
|---|---:|---:|---|
| Attente | 0,094 mV | 3,15009 V | satisfaits |
| Capture 40 ms | 3,532 mV | 3,15353 V | défaut IO |
| Émission 19,9 ms | 6,495 mV | 3,15649 V | satisfaits |
| Pointe 100 µs | 8,091 mV | 3,15809 V | défaut IO |

Le profil de charge active est le plus contraignant pour le reset dans les cas étudiés. Le minimum à U3 atteint 3,15968 V en J et 3,15786 V en P, sur des phases déjà en défaut IO. La différence entre les deux maillages sur ces maxima est respectivement 0,054 et 0,048 mV. Une chute de retour négative est possible puisque le courant d’entrée circule entre la masse de U3 et celle du PMIC.

## Méthode et limites

Le [calcul sur copies](ports.py) ajoute trois paires de pastilles à la matrice multiport de H232 et remplit les zones KiCad. [Contrôle](Influence.csv) de la variation des coefficients historiques inférieure à 0,000001 mΩ. Le [rejeu](verifier.py) somme les tensions signées sur V33 et GND en réutilisant toutes les branches simultanées. Les points d’observation sont à haute impédance. Les courants propres locaux et les tensions internes des circuits ne sont pas résolus. Rapprocher ces estimations de la tension de régulation réelle, des ondulations et des transitoires avant de fixer une garde.

Conserver l’inhibition caméra de [H257](../257-reset/README.md). Mesurer sur le même démarrage V33 au convertisseur et au superviseur, MR, ESP_EN, SYS et les rails en aval des interrupteurs. Contrôler aussi les reprises de charge. Le temps de maintien du reset intervient après le retour des conditions valides. Une mesure de tension isolée ne donne pas une temporisation de démarrage.

Rejouer en environnement jetable à basse priorité avec `bash suite.sh` dans une copie sans matrices, puis `python3 cpu.py controle python3 verifier.py`. [Surveillance CPU](ChargeCPU.csv).
