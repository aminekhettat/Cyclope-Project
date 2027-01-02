# H327 · TS entre la commande et la masse de SW1

[Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Fichiers et règles vérifiés](Empreintes.csv).

La copie repart de H326. Le via TS passe à 0,45 mm au droit de SW1. La position du bouton reste fixe. La modification du retour de C1 et de PWRON impose de dégager PWROK et EN_SENSE. Le déplacement de C1 de 35 µm vers le bord exige un décrochement local de DOVDD. C27 se décale de 4 µm vers la gauche et de 73 µm vers le bas.

| Essai | Anomalies projet | Point limitant |
|---|---:|---|
| [1](essai1/ecarts.txt) | 3 | Conflits entre PWROK et le via PWRON, perçage compris. |
| [2](essai2/ecarts.txt) | 4 | Déplacement de C27 trop proche de EN_SENSE. |
| [3](essai3/ecarts.txt) | 4 | Les deux pastilles de C27 passent à 0,147 mm de PWROK. La piste EN_SENSE se rapproche de V33. |
| [4](ecarts.txt) | 0 | Déplacement local de PWROK et réduction de la déviation de EN_SENSE. |

| Contrôle | H326 | H327 |
|---|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 |
| JLCPCB, diamètre + anneau | 10 + 10 | 9 + 9 |
| PCBWay, anneau + trou à trou | 95 + 35 | 95 + 35 |

**Fabrication bloquée.** Contrôler le retour GND de C1 et la sensibilité de TS aux commutations voisines sur la géométrie finale.
