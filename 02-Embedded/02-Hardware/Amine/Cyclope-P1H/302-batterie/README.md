# H302 · Passage batterie sous U4

[Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Fichiers et règles contrôlés](Empreintes.csv).

**Fabrication bloquée.** Les six écarts d’isolement entre BAT et les pastilles de masse 41 de U4 disparaissent. Les six autres concernent J1.

Le [premier essai](essai1/ecarts.txt) élargissait le passage central à 0,46 mm et déplaçait TP1 et un via de masse. Deux collisions de zones d’occupation et deux défauts côté GPIO44 l’invalident. La copie retenue conserve le via et décale uniquement TP1 de 40 µm vers le bas. Le centre de BAT passe de 74,200 à 74,235 mm avec une largeur de 0,34 mm. La distance nominale entre le bord de piste et le bord du disque de TP1 est de 0,160 mm. La section de 0,34 mm est plus longue. Recalculer la résistance et les pertes sur le tracé définitif.

| Contrôle | H301 | H302 |
|---|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 |
| JLCPCB | 112 | 106 |
| PCBWay | 192 | 180 |
