# H308 · Diamètres de vias à pistes fixes

[Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Contrôles KiCad](test-reports/) · [Fichiers et règles contrôlés](Empreintes.csv).

La présélection utilise les [centres candidats](../307-u96/Ouvertures.csv) dans un rayon de 110 µm. Les cinq changements retenus concernent ARM38, CHGLED, un via GND et deux vias V33. Le diamètre extérieur passe à 0,50 mm sans modifier les trous de 0,20 mm.

Le [premier essai](essai1/test-reports/JLCPCB.json) comprend un sixième via GND à proximité du trou de positionnement de J1. Le jeu trou à trou de 0,4373 mm enfreint le seuil JLCPCB de 0,4495 mm. Les deux signalements concernent la même paire. Le générateur des candidats géométriques ne prend pas en compte ce seuil spécifique. La copie finale conserve le centre et le diamètre initiaux de ce sixième via.

| Contrôle | H307 | H308 |
|---|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 |
| Vias Ø 0,40 / 0,45 / 0,50 mm | 31 / 73 / 214 | 30 / 69 / 219 |
| JLCPCB, diamètre + anneau | 31 + 31 | 30 + 30 |
| PCBWay, anneau + trou à trou | 104 + 33 | 99 + 33 |
| JLCPCB / PCBWay | 62 / 137 | 60 / 132 |

**Fabrication bloquée.** Aucun contrôle fabricant ne présente de défaut de largeur, bord, sérigraphie, isolement piste–pastille ou trou–piste. Les diamètres, anneaux et distances entre trous restent à corriger. Les marges de fabrication, la tenue électrique et la CAO mécanique devront être vérifiées sur la révision retenue.

Les [879 contacts initiaux](Recouvrements.txt) subsistent. Les [66 contrôles locaux](PassagesApres.csv) après érosion de 40 µm par bord passent. [GND In1](Plans.csv) conserve une seule composante de 835,80 mm², face à 859,39 mm² sur H227. V33 In2 conserve deux composantes pour 361,99 mm². Les [166 références et affectations de pastilles](Comparaison.txt) sont conservées.
