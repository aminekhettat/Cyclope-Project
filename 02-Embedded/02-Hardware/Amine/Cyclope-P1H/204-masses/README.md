# H204 · Influence du retour analogique sur la tension numérique

**Vérifier séparément J2.10 et J2.23 et demander la liaison interne des masses du module.** À résistance numérique fixe, la présence d’une liaison interne peut améliorer ou détériorer le minimum IO selon la qualité du contact analogique. Aucun pont supplémentaire n’est proposé sur la carte.

## Modèle

Le [calcul](partage.py) réutilise le [réseau RC H184](../184-fronts/README.md) et la résistance AL1 de H179. Il déplace les 35 mA du capteur analogique côté module, avant le retour analogique de la nappe. L’aller numérique J2.14 et son retour J2.10 valent chacun 20 mΩ à 25 °C. Les trois branches de nappe et connecteur reçoivent le facteur 1,17685 à chaud. La résistance interne entre les deux masses est une hypothèse directe à chaud. Le cas ouvert emploie 1 GΩ.

Le banc reprend l’horloge de 20 MHz et les transitions de l’acquittement H174 pendant 35 µs. Le signal est mesuré entre IO et la masse numérique du module. Les chiffres ci-dessous sont les minima par rapport à la garde projet de 2,705 V. Toutes les valeurs restent au-dessus de 2,700 V dans ce modèle.

| J2.23 à 25 °C | Masses séparées | Liaison 1 Ω | Liaison 100 mΩ | Liaison 10 mΩ |
|---|---:|---:|---:|---:|
| 20 mΩ | −69 µV | −31 µV | +182 µV | +503 µV |
| 50 mΩ | −69 µV | −64 µV | −40 µV | −15 µV |
| 100 mΩ | −69 µV | −114 µV | −273 µV | −384 µV |

Dans le [bilan](Bilan.csv), un courant positif traverse la liaison de la masse numérique vers la masse analogique. À 10 mΩ de liaison, ce courant atteint +20,75 mA avec J2.23 à 20 mΩ. Il s’inverse et atteint −11,58 mA avec J2.23 à 100 mΩ. L’effet sur le bruit image reste inconnu. Ne pas supposer que le second contact améliore la qualité du retour.

La limite ouverte recoupe les cinq tensions de H184 à moins de 0,1 nV. Pour les deux cas extrêmes à 10 mΩ, diviser le pas par deux de 0,125 à 0,0625 ns change les gardes de moins de 0,001 µV. Il s’agit d’un contrôle numérique du même modèle. Les inductances, l’impédance interne réelle, les effets du vieillissement et les valeurs de contact doivent encore être vérifiés. [AMDEC](AMDEC.csv) ouverte.

Sous jetable.py à priorité basse, utiliser `bash suite.sh` puis `python3 cpu.py bilan python3 rapport.py`. [Journal CPU](ChargeCPU.csv).
