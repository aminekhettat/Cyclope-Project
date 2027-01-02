# H311 · Passage AL2 et alimentation de C20

**Fabrication bloquée.** [Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Contrôles KiCad](test-reports/) · [Fichiers et règles contrôlés](Empreintes.csv).

Le centre du via AL2 passe de (110,300 · 69,595) à (110,294 · 69,572) mm. Son diamètre passe de 0,40 à 0,45 mm avec un perçage constant de 0,20 mm. C20 et les coudes VSYS associés se déplacent de 61 µm vers le haut. Les largeurs restent inchangées.

| Contrôle | H227 | H308 | H310 | H311 |
|---|---:|---:|---:|---:|
| ERC, ouvertures et parité | 0 | 0 | 0 | 0 |
| DRC projet, largeur / isolement / bord | 29 / 45 / 22 | 0 | 0 | 0 |
| JLCPCB | 966¹ | 60 | 56 | 54 |
| PCBWay | 732¹ | 132 | 132 | 132 |
| Vias Ø 0,40 / 0,45 / 0,50 mm | 318 / 0 / 0 | 30 / 69 / 219 | 28 / 71 / 219 | 27 / 72 / 219 |

¹ Les rapports initiaux étaient plafonnés dans certaines familles. Ces comptes concernent des signalements et ne représentent pas un nombre de pièces distinctes.

JLCPCB relève 27 diamètres et 27 anneaux sur les mêmes vias. PCBWay relève 99 anneaux et 33 espacements entre trous. Le jeu théorique AL2–VBUS sur le segment horizontal de 0,20 mm est de 70,050 − 69,572 − 0,225 − 0,100 = 0,153 mm. Il reste 3 µm par rapport au minimum projet de 0,15 mm, à confronter aux tolérances du procédé.

Les [879 contacts](Recouvrements.txt) et les [64 passages périphériques](PassagesApres.csv) sont vérifiés. [GND In1](Plans.csv) reste d’un seul tenant sur 835,69 mm², V33 In2 en deux parties sur 361,89 mm². Les [166 références et affectations de pastilles](Comparaison.txt) sont conservées face à H227.
