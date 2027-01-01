# H185 · Une fenêtre sans vidéo suffit-elle pendant l’acquittement ?

**Non dans le cas 30 pF étudié.** La plus petite garde continue de [H183](../183-creneau/README.md) passe de +34,9 µV à −172,8 µV sur les fronts, et à −324,2 µV avec la moitié de la capacité de découplage. Le minimum reste au-dessus de 2,70 V. La garde de projet de 5 mV est entamée.

## Résultats au module en µV par rapport à 2,705 V

| Charge XCLK | Découplage | Radio | Calcul continu | Moyenne du plateau | Minimum |
|---|---:|---|---:|---:|---:|
| [30 pF](Silence-30-100-0.csv) | 100 % | repos | 34,9 | 53,8 | −172,8 |
| [30 pF](Silence-30-100-1.csv) | 100 % | émission | 163,5 | 182,4 | −44,2 |
| [30 pF](Silence-30-50-0.csv) | 50 % | repos | 34,9 | 53,8 | −324,2 |
| [30 pF](Silence-30-50-1.csv) | 50 % | émission | 163,5 | 182,4 | −195,7 |
| [15 pF](Silence-15-50-0.csv) | 50 % | repos | 333,0 | 351,7 | 106,7 |
| [15 pF](Silence-15-50-1.csv) | 50 % | émission | 461,6 | 480,3 | 235,2 |

Le [modèle RC](../184-fronts/README.md) reprend H182 à 20 MHz et une boucle symétrique de 40 mΩ à 25 °C. Le [script](silence.py) annule les commutations TXU, recalcule les courants de retour et adapte la charge de la porte U161 à chaque période. Les courants du capteur restent imposés. Aucun lien n’est établi entre silence du bus et capacité réelle de programmation de la caméra dans cet état. La tension différentielle peut augmenter avec l’émission sous l’effet des retours communs modélisés. Ne pas utiliser la radio pour corriger la marge.

Maintenir l’étude de la configuration hors trame. Mesurer la capacité de ligne et les creux avec les masses réelles. [AMDEC](AMDEC.csv). Rejouer sous jetable.py à priorité basse avec `bash suite.sh`. [Journal CPU](ChargeCPU.csv).
