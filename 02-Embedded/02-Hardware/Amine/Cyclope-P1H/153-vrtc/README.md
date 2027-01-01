# Cyclope GEN3 · H153 · Alimentation VRTC de l’indicateur de charge

**Essai sur copie. Fabrication et mise sous tension bloquées.** Le [PCB](KiCad/Cyclope.kicad_pcb) relie VRTC de U1 et C27 à R23. La [liaison CHGLED](Ouverts.csv) entre D9 et U1.1 reste ouverte. La LED de charge reste donc inopérante. [H150](../150-v33/README.md) reste la référence de conception.

## Ce qui a changé depuis H152

VRTC utilise 52,172 mm de cuivre au total et deux vias. La partie longue est sur In2, en largeur 0,13 mm. Le passage entre les pastilles de C110 est sur F.Cu, en largeur 0,11 mm. Déplacement de TP22 de 0,050 mm et C110 de 0,0275 mm. Les 164 autres implantations, les quatre couches, le millimètre d’épaisseur, le schéma et la [BOM](BOM.csv) sont conservés. Le routage totalise 2 443,54 mm et 318 vias.

| Contrôle KiCad | Résultat H153 |
|---|---|
| [ERC](erc.rpt) | 0 erreur et 0 avertissement |
| [DRC aux règles H150](drc.rpt) | 33 largeurs, 44 espacements et 6 retraits au bord en écart. Une liaison ouverte |
| [DRC expérimental](essai/drc.rpt) | 0 violation géométrique, une liaison ouverte |
| Parité schéma–PCB | 0 écart dans les deux rapports |
| [Vias proches du plan principal au test de 0,30 mm](Plans.csv) | GND 68/68 et V33 22/28 comme H152 |

Les 69 écarts de H152 subsistent. Les 14 supplémentaires concernent six segments fins, deux jeux de 0,145 mm face à C110 et six segments proches du bord. Le projet garde ses règles initiales. Le [profil expérimental](essai/Cyclope.kicad_dru) ajoute 0,25 mm au bord pour VRTC sur In2, 0,11 mm de largeur sur la face avant pour VRTC et 0,14 mm de jeu face à C110. Les règles H152 des cinq commandes restent expérimentales.

## Limites et prochaines vérifications

Le retrait nominal minimal de 0,25 mm laisse 0,05 mm au-dessus du minimum de 0,20 mm publié par [JLCPCB pour un bord fraisé](https://jlcpcb.com/capabilities/pcb-capabilities). Ce chiffre est une marge de dessin. La tolérance de détourage standard annoncée de ±0,20 mm impose de confirmer le procédé et la panélisation. Écarter le rainurage sur ce bord. Chercher à augmenter ce retrait. Contrôler les retours, le couplage et la résistance après la fermeture de CHGLED.

Les [distances aux rectangles des pastilles](Percages.csv) signalent 0,116 mm près de U151.6 pour le nouveau via, mesure conservative à vérifier sur la forme réelle avant fabrication. KiCad ne relève aucune violation trou–cuivre. La surface V33 principale au test de 0,30 mm passe de 221,87 à 215,00 mm². Ce test ne mesure ni impédance ni échauffement.

Les [69 risques ouverts](AMDEC.csv) incluent le détourage de VRTC. Les [50 codes pour 135 pièces](Achats.csv) restent à confirmer en stock. Le [scénario haut](Masse.csv) reste à 55,554 g, sans nouvelle pesée. Les essais de charge hors firmware et les qualifications électrique, mécanique et thermique restent indispensables.

## Reproduction

Depuis ce dossier, lancer `bash reproduire153.sh` avec KiCad CLI, Python pcbnew et Shapely. Conserver les dossiers H150 et H152 dans le dépôt. Le script reconstruit le cuivre, remplit les zones et vérifie les deux profils. Le profil expérimental est appliqué dans un répertoire temporaire. Le test exige explicitement que CHGLED reste la seule ouverture de ce témoin. Il ne valide pas une mise en fabrication.
