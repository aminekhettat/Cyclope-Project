# Cyclope GEN3 · H156 · Distribution électrique

Étude sur copies à partir de BG_WORK d7e5d50, dépôt initial propre. Fabrication et mise sous tension bloquées.

## Identité des références

Les [dix empreintes de contrôle](Identite.csv) sont identiques pour les quatre couches cuivre, les masques, la pâte, le contour et le perçage mixte. Seules les lignes de date des exports sont retirées. La sérigraphie diffère volontairement. Les zones de cette comparaison sont celles des PCB sauvegardés.

| Carte | ERC | DRC initial | DRC expérimental | Essai à 0,1016 mm |
|---|---|---|---|---|
| H154 | [0](H154-erc.json) | [108](H154-reference.json) | [0](H154-essai.json) | [12](H154-1016.json) |
| H155 | [0](H155-erc.json) | [108](H155-reference.json) | [0](H155-essai.json) | [12](H155-1016.json) |

Aucune ouverture ni divergence schéma–PCB. Le profil de référence signale 39 largeurs, 47 jeux et 22 retraits. Le troisième profil relève uniquement le minimum expérimental de 0,10 à 0,1016 mm sur copie temporaire. Reproduire avec Python 3 et KiCad CLI 9.0.8 via `python3 controle.py`. Aucun des profils ne vaut accord fabricant.
