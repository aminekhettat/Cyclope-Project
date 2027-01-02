# H332 · Accès BOOT au droit de la pastille U4.27

[Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Fichiers et règles vérifiés](Empreintes.csv).

La copie repart de H331. Le déplacement de R13 permet de remonter le via BOOT et de l’agrandir à 0,45 mm tout en conservant le perçage à 0,20 mm. La modification du coude ARM38 en face avant et de V33 et ARM_N en couche interne dégage la zone sans changer les pastilles ni le brochage. Le point d’essai TP3 doit rester accessible pour la programmation et le dépannage. Vérifier la tension au démarrage et le couplage avec les signaux adjacents sur la révision retenue.

| Contrôle | H331 | H332 |
|---|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 |
| JLCPCB, diamètre + anneau | 3 + 3 | 2 + 2 |
| PCBWay, anneau + trou à trou | 95 + 36 | 95 + 36 |

**Fabrication bloquée.** Les deux vias à traiter sont ESP_EN et RUN au droit du décrochement.
