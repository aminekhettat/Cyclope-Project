# H306 · Isolement de SCK face à BAT et GND

**Fabrication bloquée.** [Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Contrôles KiCad](test-reports/) · [Fichiers et règles contrôlés](Empreintes.csv).

| Mesure | H305 | H306 |
|---|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 |
| JLCPCB | 64 | 64 |
| PCBWay, anneau + trou à trou + trou à piste | 104 + 33 + 1 | 104 + 33 + 0 |
| PCBWay, total | 138 | 137 |

Le [premier essai](essai1/ecarts.txt) de déplacement groupé introduit 26 écarts projet. Le [second](essai2/test-reports/PCBWay.json) décale le via SCK de 3 µm et reporte le défaut côté GND. Les deux sont rejetés.

La solution conserve le via et les largeurs. Le segment BAT sur In2 passe de 64,768068 à 64,765068 mm, raccords à 45°. Le jeu nominal trou–BAT vaut 65,370064 − 64,765068 − 0,250 − 0,100 = 0,254996 mm pour 0,254 mm requis. La marge de 0,996 µm et le jeu BAT–TS de 0,151068 mm exigent une revue de tolérances. Le DRC nominal ne démontre aucune marge industrielle.
