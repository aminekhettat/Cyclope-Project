# H221 · Résistance admissible de U151 en présence des fronts

**Ne pas remplacer U151 sur la seule valeur typique de sa résistance.** Sur H164 à cuivre interne 18 µm, la garde IO de 2,705 V est franchie entre 124 et 125 mΩ dans le cas symétrique. Avec un retour à 30 mΩ, le passage se produit entre 83 et 84 mΩ. La limite ne prévoit aucune réserve supplémentaire pour les tolérances.

Le [calcul RC](essai.py) reprend le point extrême [H219](../219-fronts/README.md) à 24 MHz, 30 pF externes, WROOM à 95 mA, acquittement distant, découplage réduit de moitié et masses séparées. Il revient aux matrices H174 à 18 µm. Seule la résistance de passage à chaud change pour chaque répartition. La pente, la décharge, les fuites et la protection inverse ne sont pas modélisées ici.

| Aller / retour à 25 °C | Garde à 175 mΩ | Garde à 120 mΩ | Dernier point positif | Premier point négatif |
|---|---:|---:|---:|---:|
| 30 / 10 mΩ | −225 µV | +1 069 µV | 165 mΩ | 166 mΩ |
| 20 / 20 mΩ | −1 186 µV | +107 µV | 124 mΩ | 125 mΩ |
| 10 / 30 mΩ | −2 148 µV | −855 µV | 83 mΩ | 84 mΩ |

Les [bornes](Limites.csv) sont vérifiées par deux calculs transitoires de part et d’autre de chaque estimation linéaire. Les écarts de quelques microvolts servent à encadrer le modèle. Ils ne constituent pas une précision de mesure sur carte.

## Comparaison des options

- [TPS22917DBVR](https://www.ti.com/lit/ds/symlink/tps22917.pdf#page=6), [JLCPCB C2681320](https://jlcpcb.com/partdetail/TexasInstruments-TPS22917DBVR/C2681320), implanté en U151 et U152. Les maxima de 175 mΩ à 1,8 V et 140 mΩ à 3,6 V sont spécifiés à 200 mA jusqu’à 85 °C. Demander la borne applicable près de 2,716 V au courant du montage.
- [TPS22916CYFPR](https://www.ti.com/lit/ds/symlink/tps22916.pdf#page=5), [JLCPCB C2680319](https://jlcpcb.com/partdetail/TexasInstruments-TPS22916CYFPR/C2680319). Les maxima correspondants de 150 et 120 mΩ ne garantissent pas 124 mΩ ici. L’empreinte et la montée changent. Les [essais H98](../98-commutateurs/README.md) n’autorisent pas une substitution directe.
- Les [TPS22953 et TPS22954](https://www.ti.com/lit/ds/symlink/tps22953.pdf#page=26) séparent le blocage inverse hors commande et la décharge rapide entre deux références différentes. Aucun des deux ne reprend seul ces deux fonctions. Ne pas supprimer de sécurité pour réduire la résistance.

Les liens catalogue ne garantissent ni stock ni prix du lot. Aucun achat ni changement de schéma. Reproduction sous jetable.py à priorité basse avec `bash suite.sh` puis `bash bornes.sh`. Le [journal CPU](ChargeCPU.csv) conserve une erreur initiale de chemin vers les matrices, corrigée avant les douze essais. [AMDEC](AMDEC.csv).
