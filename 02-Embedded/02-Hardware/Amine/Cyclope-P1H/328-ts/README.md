# H328 · TS près du via PWDN et de la branche BAT

[Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Fichiers et règles vérifiés](Empreintes.csv).

Sur copie de H327, le via TS se décale de 4 µm vers la gauche et de 21 µm vers le bas. Le [premier essai](essai1/ecarts.txt) approchait C2 à 0,1362 mm. Le second décale le tronçon PWDN de 15 µm. Le [deuxième essai](essai2/ecarts.txt) réduit la garde BAT à 0,1481 mm. Le troisième recentre le via. Le diamètre extérieur passe de 0,40 à 0,45 mm avec perçage maintenu à 0,20 mm. La déviation de BAT sur In2 conserve la largeur de 0,28 mm et n’empiète pas sur les tronçons adjacents de 0,56 et 0,54 mm. Les deux diagonales de 45,932 µm de projection ajoutent environ 38 µm au trajet électrique. Le calcul de résistance à chaud devra inclure cette longueur et le minimum de cuivre fini. Vérifier également l’influence des transitoires BAT sur la lecture de la sonde.

| Contrôle | H327 | H328 |
|---|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 |
| JLCPCB, diamètre + anneau | 9 + 9 | 8 + 8 |
| PCBWay, anneau + trou à trou | 95 + 35 | 95 + 35 |

**Fabrication bloquée.** La marge nominale par rapport à la règle projet est faible. Le calcul géométrique donne environ 0,151 mm entre l’anneau et le bord de DOVDD, pour un minimum de 0,150 mm.
