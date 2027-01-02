# H317 · REQ_IO et VSYNC

**Fabrication bloquée.** [Carte remplie](Correction/Cyclope.kicad_pcb) · [Schéma](Correction/Cyclope.kicad_sch) · [Rapports KiCad](test-reports/) · [Fichiers et règles contrôlés](Empreintes.csv).

La copie porte le via REQ_IO à 0,45 mm en (93,222 · 80,835) mm. Le trou reste à 0,20 mm. La diagonale de VSYNC se déplace de 95 µm en projection horizontale. Le [premier essai](essai1/ecarts.txt) à 130 µm réduisait le jeu vers le via V33 à 138,2 µm. Vérifier la marge temporelle vidéo et le retour de masse sur le tracé retenu.

| Contrôle | H316 | H317 |
|---|---:|---:|
| ERC, DRC projet, ouvertures et parité | 0 | 0 |
| JLCPCB, diamètre + anneau | 22 + 22 | 21 + 21 |
| PCBWay, anneau + trou à trou | 95 + 31 | 95 + 31 |
| JLCPCB / PCBWay | 44 / 126 | 42 / 126 |
