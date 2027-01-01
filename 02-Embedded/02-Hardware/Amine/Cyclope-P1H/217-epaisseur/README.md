# H217 · Comparer deux épaisseurs de cuivre interne sur H164

**Option de procédé à instruire, sans modification de la carte.** Conserver 35 µm finis sur les deux faces, passer de 18 à 35 µm sur In1 et In2, garder les 318 vias et un dépôt modélisé de 18 µm. Les quatre couches, le contour, le schéma et les 166 implantations [H164](../164-diodes/README.md) sont inchangés. Aucun coût de fabrication confirmé.

Le [guide JLCPCB](https://jlcpcb.com/help/article/jlcpcb-copper-weight) associe 35 µm à 1 oz et annonce des jeux et largeurs minimaux de 0,09 mm sur FR4 multicouche pour 0,5 et 1 oz. Il conditionne la disponibilité au nombre de couches et à l’épaisseur. Demander l’empilage réel quatre couches de 1 mm, le cuivre fini garanti et les épaisseurs de diélectrique avant tout choix. Les [contrôles H218](../218-percages/README.md) relèvent des trous thermiques à la limite du procédé et un supplément estimé de 0,216 g de cuivre. Le dépassement des 50 g reste bloquant.

## Résistances à 20 °C, mêmes ports et pas de maillage

| Trajet | H164 en mΩ | Option en mΩ |
|---|---:|---:|
| BAT J3.1 vers U1.33 | 62,277 | 40,016 |
| Retour pack | 12,288 | 11,212 |
| V33 vers WROOM | 50,354 | 29,789 |
| AL1 vers U151 | 128,513 | 82,664 |
| AL2 vers U152 | 262,092 | 167,413 |
| DVDD vers J2.15 | 157,066 | 90,274 |

Les [27 trajets](Comparaison.csv) incluent H155, H164, les chutes de crête et les pertes efficaces à 70 °C pour les mêmes charges. La somme aller et retour du pack passe de 74,565 à 51,229 mΩ pour ce port seul. La [convergence](Convergence.csv) sur six réseaux donne au plus 0,85 % d’écart entre les deux maillages. Le [solveur](../158-retours/ports.py) conserve les espacements de 0,13 / 0,74 / 0,13 mm entre plans conducteurs du modèle initial. L’étude isole le changement de section. Les contributions des retours communs doivent être appliquées via les matrices, sans ajouter deux fois la masse.

## Tension caméra

La [grille H174 rejouée](Grille.csv) utilise les matrices recalculées sur la copie temporaire, la même batterie à 3,70 V et 140 mΩ, le cuivre à 70 °C et la même garde IO de 2,705 V. La ligne AL1 est prise au pas de 20 µm, soit 82,738 mΩ. Les colonnes DV0 et AV0 restent mesurées sur le PCB avant la nappe dans le modèle.

| Boucle symétrique à 25 °C | H164 conformes | Option conforme | Garde minimale de l’option |
|---|---:|---:|---:|
| 26 mΩ | 144/144 | 144/144 | +1,379 mV |
| 40 mΩ | 66/144 | 144/144 | +0,494 mV |
| 80 mΩ | 0/144 | 0/144 | −2,035 mV |

Ces résultats ne couvrent pas les creux rapides, le vieillissement des contacts ni les surtensions en défaut. Une résistance DVDD plus faible peut augmenter le transfert de charge vers la caméra. Garder la référence H164 jusqu’à vérification.

Sous jetable.py à priorité basse, utiliser `bash suite.sh` dans une copie sans les fichiers 217-*.csv pour recalculer les 23 extractions. Le script reprend les résultats déjà présents. Puis `python3 cpu.py bilan python3 bilan.py` et `python3 cpu.py grille python3 modele.py`. [Journal CPU](ChargeCPU.csv) et [AMDEC](AMDEC.csv).
