# H235 · Sections à garantir sur H227

**La charge active dépasse le critère interne à deux endroits indépendants.** Même avec les largeurs dessinées entières et 35 µm externes, USB5 offre 0,240 × 0,035 = 0,00840 mm² contre 0,00842 mm² demandés par l’interpolation, écart trop petit pour conclure avec la précision de l’abaque. Sur VBUS, 0,1955 × 0,035 = 0,00684 mm² laisse un déficit d’environ 19 %. Un changement de cuivre interne seul ne résout donc pas le problème.

## Coupes à contrôler

Chaque droite sépare les bornes du réseau, traverse un seul intervalle conducteur sur les quatre couches et évite les trous. Le courant de ce réseau doit passer par cette coupe dans le modèle stationnaire. Le cuivre est celui de H227. Les facteurs de largeur 80 %, les épaisseurs de test et les courants efficaces proviennent de [H232](../232-courant/README.md). [H234](../234-partage/README.md) explique pourquoi le partage des contacts de J1 ne réduit pas le courant traversant ces coupes.

| Réseau et centre en mm | Cuivre testé, largeur × épaisseur en µm | Marge du filtre +10 K en charge seule | En activité |
|---|---:|---:|---:|
| VBUS B, (110,473 / 70,033) | 156,1 × 30 | −27,2 mA | −129,8 mA |
| VBUS B, (110,000 / 70,050) | 160 × 30 | −22,9 mA | −125,5 mA |
| USB5 B, (111,000 / 73,300) | 192 × 30 | +12,8 mA | −89,7 mA |

Ces résultats J concernent les coupes, sans remplacer le criblage conservateur à pas discrets sur le réseau complet. P diffère de moins de 0,1 mA ici. L’union des segments au coude de VBUS donne une largeur locale de 195,17 µm avec le modèle H156 et 195,50 µm avec 512 subdivisions par quadrant. Une coupe au milieu du segment de 180 µm, perpendiculaire à celui-ci, traverse aussi le cuivre voisin. La recherche de distance entre bords tient compte de ce recouvrement.

## Seuils de décision

- À 30 µm externes, il faudrait au moins 281 µm finis en activité et 181 µm en charge seule, arrondis au µm supérieur, sans réserve. Au coude VBUS à 156,1 µm finis, il faudrait respectivement 53,92 et 34,69 µm d’épaisseur. Le nominal de 35 µm ne garantit pas cette dernière valeur.
- Sur BAT In2 en (108,45 / 66,80), le courant de service atteint 320 mA. La cible vaut 8,33 mil². À 14 µm internes, il faudrait 384,03 µm finis contre 192 µm testés. La section de 4,17 mil² est hors domaine. À 30 µm internes, P offre localement +14,3 mA, sous réserve de résoudre les [écarts de fabrication](../230-fabricabilite/README.md). Le cas de contrainte supérieur à 1 A ne respecte déjà plus les tensions.
- Demander une borne de section finie après gravure sur les quatre coupes et la métallisation minimale des fûts. Contrôler ensuite les pertes et températures en coque avec le profil de charge usine et le profil actif. Si ces garanties manquent, la qualification reste ouverte. Aucun changement de consigne, de piste ou d’empilage.

[Tableau des 16 résultats](Coupes.csv). Les colonnes de largeur et d’épaisseur requises font varier une seule dimension à la fois. La section en mil² vaut largeur en mm multipliée par épaisseur en µm et divisée par 0,64516. L’interpolation inverse reprend les lectures du [graphique de H232](../232-courant/README.md) dans leur domaine. Elle ne modélise pas la diffusion thermique autour du coude court ni les températures peau et cellule.

Reproduire sous jetable.py à priorité basse avec les dépendances de H232 et la commande `python3 cpu.py finesse python3 coupes.py`. [Journal CPU](ChargeCPU.csv). [AMDEC](AMDEC.csv).
