# H323 · Passage CHGLED au droit de SW2

[Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Fichiers et règles vérifiés](Empreintes.csv).

La copie repart de H322. Le via CHGLED près de SW2 passe de 0,40 à 0,45 mm avec perçage maintenu à 0,20 mm. La piste IRQ passe entre le via et C2, avec deux coudes supplémentaires. VRTC et DOVDD contournent le via sur In2. Le via PWDN de 0,50 mm se décale d’environ 54 µm. Le coude AL2 sur B.Cu passe entre ce via et la masse de SW2. La largeur reste de 0,18 mm. Le segment oblique est choisi pour dégager simultanément les deux obstacles. Aucun changement de composant.

| Essai | Anomalies projet | Point limitant |
|---|---:|---|
| [1](essai1/ecarts.txt) | 5 | Les quatre couches voient le même conflit entre vias AL2 et PWDN. La piste AL2 passe également trop près de PWDN. |
| [2](essai2/ecarts.txt) | 1 | La masse de SW2 laisse 0,1191 mm au lieu de 0,15 mm. |
| [3](essai3/ecarts.txt) | 1 | Le premier coude laisse 0,1259 mm. |
| [4](ecarts.txt) | 0 | Coude AL2 déplacé vers la droite en conservant la section. |

| Contrôle | H322 | H323 |
|---|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 |
| JLCPCB, diamètre + anneau | 14 + 14 | 13 + 13 |
| PCBWay, anneau + trou à trou | 95 + 34 | 95 + 35 |

**Fabrication bloquée.** Contrôler la chute sous charge et le retour des rails modifiés après convergence. Le profil de comparaison PCBWay présente un écart supplémentaire entre perçages.
