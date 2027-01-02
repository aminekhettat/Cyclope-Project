# H329 · CC2 et PWDN près de C2

[Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Fichiers et règles vérifiés](Empreintes.csv).

La copie repart de H328. Les deux vias CC2 et PWDN passent de 0,40 à 0,45 mm. Les déplacements des retours de masse et de SCK dégagent les deux faces et In2. La diagonale VSYS de 0,24 mm conserve sa largeur et rejoint la pastille de C30. Le [premier essai](essai1/ecarts.txt) approchait CC2 à 0,1471 mm. Le second modifie le raccordement des deux sections de VSYS. Vérifier le retour de C2 et les perturbations sur PWDN en présence des commutations du convertisseur.

| Contrôle | H328 | H329 |
|---|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 |
| JLCPCB, diamètre + anneau | 8 + 8 | 6 + 6 |
| PCBWay, anneau + trou à trou | 95 + 35 | 95 + 35 |

**Fabrication bloquée.** Contrôler les nouvelles longueurs et les passages proches des pastilles à la fin de la série.
